#!/usr/bin/env python3
"""Verify the Global96 20-panel out-of-sample negative-control receipt.

Default mode uses only the Python standard library so CI requires no extra
dependencies. Pass --spot-check (requires NumPy) to independently recompute
Block 1 (Rv), Block 2 (Fv), and Block 3 (fm) from first principles in
complex128 for the 96_0 benchmark peak and the two largest random-panel peaks.
"""

from __future__ import annotations

import argparse
import csv
import math
import pathlib
import statistics
import sys

HERE = pathlib.Path(__file__).resolve().parent
RECEIPT = HERE / "receipt"
PANELS_LIST = HERE / "panels_list.tsv"

MOD69 = 3**69
MOD84 = 3**84
MOD90 = 3**90
MOD96 = 3**96
N19 = 19683
S_FLOAT = float(1 << 40)
MASS96 = 2 * (3**68) - 1458
UNIT_MID = 355723497210153601.5 / (6.0 * (2.0**741))
SCALE_CONST = float(MASS96) * (2.0**640) * UNIT_MID

THRESHOLD_96_2 = 144791.0
THRESHOLD_GLOBAL = 187105.0


def parse_kv_file(path: pathlib.Path) -> dict[str, str]:
    out: dict[str, str] = {}
    for raw in path.read_text(encoding="utf-8-sig").splitlines():
        line = raw.strip()
        if not line or ":" not in line:
            continue
        k, v = line.split(":", 1)
        out[k.strip()] = v.strip()
    return out


def verify_panels_list() -> dict[str, int]:
    with PANELS_LIST.open("r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    assert len(rows) == 21, f"Expected 21 rows in panels_list.tsv, got {len(rows)}"

    seen_ids: set[str] = set()
    seen_c0: set[int] = set()
    panels: dict[str, int] = {}
    for row in rows:
        pid = row["panel_id"]
        role = row["role"]
        c0 = int(row["c0"])
        assert pid not in seen_ids, f"Duplicate panel_id: {pid}"
        assert c0 not in seen_c0, f"Duplicate c0 for {pid}"
        assert 0 < c0 < MOD69, f"c0 out of (0, 3^69) for {pid}"
        assert c0 % 3 != 0, f"c0 divisible by 3 for {pid}"
        if pid == "96_0":
            assert role == "selftest"
        else:
            assert pid.startswith("rand96_") and role == "healthcheck"
        seen_ids.add(pid)
        seen_c0.add(c0)
        panels[pid] = c0

    expected_rand = {f"rand96_{i:02d}" for i in range(1, 21)}
    assert set(panels.keys()) == ({"96_0"} | expected_rand), "Unexpected panel set"
    return panels


def verify_selftest() -> None:
    st = parse_kv_file(RECEIPT / "selftest.txt")
    assert st.get("VERDICT") == "PASS", st
    assert st.get("PANEL") == "96_0", st
    assert st.get("BLOCK4_G0") == "(-4669230,3217597)", st
    assert st.get("BLOCK3_OVER_2P51") == "18", st
    assert st.get("PEAKS_CHECKED") == "6249595,46975,8004665", st


def verify_tables() -> tuple[list[float], list[float], float]:
    with (RECEIPT / "bands_detail.tsv").open("r", encoding="utf-8-sig", newline="") as f:
        brows = list(csv.DictReader(f, delimiter="\t"))
    assert len(brows) == 66, f"Expected 66 band rows, got {len(brows)}"

    expected_pairs: set[tuple[str, int]] = set()
    for i in range(1, 21):
        pid = f"rand96_{i:02d}"
        for b in (15, 14, 13):
            expected_pairs.add((pid, b))
        if i <= 3:
            for b in (12, 11):
                expected_pairs.add((pid, b))

    bands_map: dict[tuple[str, int], dict[str, str]] = {}
    by_panel: dict[str, list[dict[str, str]]] = {}
    for row in brows:
        pid = row["panel"]
        band = int(row["band"])
        key = (pid, band)
        assert key not in bands_map, f"Duplicate (panel, band): {key}"
        bands_map[key] = row
        by_panel.setdefault(pid, []).append(row)

        wt_lo = float(row["wt_lo"])
        wt_hi = float(row["wt_hi"])
        c16_lo = float(row["cost_1_6_lo"])
        c16_hi = float(row["cost_1_6_hi"])
        p6_lo = float(row["panel_x6_lo"])
        p6_hi = float(row["panel_x6_hi"])
        assert 0.0 <= wt_lo <= wt_hi, f"Bad weight interval at {key}"
        assert 0.0 <= c16_lo <= c16_hi, f"Bad cost_1_6 interval at {key}"
        assert 0.0 <= p6_lo <= p6_hi, f"Bad panel_x6 interval at {key}"
        assert abs(p6_lo - 6.0 * c16_lo) <= 1e-4, f"panel_x6_lo != 6*cost_1_6_lo at {key}"
        assert abs(p6_hi - 6.0 * c16_hi) <= 1e-4, f"panel_x6_hi != 6*cost_1_6_hi at {key}"

    assert set(bands_map.keys()) == expected_pairs, "Unexpected (panel, band) set"

    with (RECEIPT / "peaks_top.tsv").open("r", encoding="utf-8-sig", newline="") as f:
        prows = list(csv.DictReader(f, delimiter="\t"))
    assert len(prows) == 66, f"Expected 66 peak rows, got {len(prows)}"
    peak_keys: set[tuple[str, int]] = set()
    for row in prows:
        key = (row["panel"], int(row["band"]))
        assert key not in peak_keys, f"Duplicate peak key: {key}"
        peak_keys.add(key)
        b = bands_map[key]
        assert int(row["class_i"]) == int(b["peak_i"]), f"class_i mismatch at {key}"
        assert abs(float(row["d_hi"]) - float(b["peak_d_hi"])) <= 1e-4, f"d_hi mismatch at {key}"
        assert abs(float(row["panel_x6_hi"]) - float(b["peak_x6_hi"])) <= 1e-4, (
            f"peak_x6_hi mismatch at {key}"
        )
        assert abs(float(row["panel_x6_hi"]) - 6.0 * float(row["cost_1_6_hi"])) <= 1e-4
    assert peak_keys == expected_pairs

    with (RECEIPT / "panels_summary.tsv").open("r", encoding="utf-8-sig", newline="") as f:
        srows = list(csv.DictReader(f, delimiter="\t"))
    assert len(srows) == 20, f"Expected 20 summary rows, got {len(srows)}"

    ge13_list: list[float] = []
    all_list: list[float] = []
    max_single_peak = 0.0
    over_96_2 = 0
    over_global = 0

    for row in srows:
        pid = row["panel"]
        rows_p = by_panel[pid]
        min_band = min(int(r["band"]) for r in rows_p)
        cls_done = sum(int(r["count"]) for r in rows_p)
        ge13 = sum(float(r["panel_x6_hi"]) for r in rows_p if int(r["band"]) >= 13)
        all_hi = sum(float(r["panel_x6_hi"]) for r in rows_p)
        max_pk = max(float(r["peak_x6_hi"]) for r in rows_p)

        assert int(row["min_band"]) == min_band, f"min_band mismatch for {pid}"
        assert int(row["classes_done"]) == cls_done, f"classes_done mismatch for {pid}"
        assert abs(float(row["panel_x6_ge13_hi"]) - ge13) <= 0.02, f"ge13 mismatch for {pid}"
        assert abs(float(row["panel_x6_all_done_hi"]) - all_hi) <= 0.02, f"all mismatch for {pid}"
        assert abs(float(row["max_peak_x6_hi"]) - max_pk) <= 0.02, f"max_peak mismatch for {pid}"

        expected_verdict = (
            "RED_FLAG_OVER_187105"
            if all_hi >= THRESHOLD_GLOBAL
            else ("WARNING_OVER_96_2" if all_hi >= THRESHOLD_96_2 else "HEALTHY")
        )
        assert row["verdict"] == expected_verdict, (
            f"verdict mismatch for {pid}: got {row['verdict']}, expected {expected_verdict}"
        )

        ge13_list.append(ge13)
        all_list.append(all_hi)
        if max_pk > max_single_peak:
            max_single_peak = max_pk
        if all_hi >= THRESHOLD_96_2:
            over_96_2 += 1
        if all_hi >= THRESHOLD_GLOBAL:
            over_global += 1

    vd = parse_kv_file(RECEIPT / "verdict.txt")
    assert int(vd["RandomNewPanels"]) == 20
    assert abs(float(vd["Mean_Panel_x6_ge13_hi"]) - statistics.mean(ge13_list)) <= 0.05
    assert abs(float(vd["Max_Panel_x6_ge13_hi"]) - max(ge13_list)) <= 0.05
    mean_done_field = vd["Mean_Panel_x6_done_hi"].split()[0]
    assert abs(float(mean_done_field) - statistics.mean(all_list)) <= 0.05
    assert abs(float(vd["Max_Panel_x6_done_hi"]) - max(all_list)) <= 0.05
    assert abs(float(vd["Max_Single_Peak_x6_hi"]) - max_single_peak) <= 0.05
    assert int(vd["Count_Over_96_2_144791"]) == over_96_2 == 5
    assert int(vd["Count_Over_Global_187105"]) == over_global == 5
    assert vd["OverallVerdict"] == "STOP_LOSS_TRIGGERED (panel exceeded 187105)"

    return ge13_list, all_list, max_single_peak


def run_spot_check(panels: dict[str, int]) -> None:
    import numpy as np

    st = [0, 3, 12, 39, 120, 363, 1092, 3279]
    g_cnt3 = np.zeros(3279, dtype=np.int64)
    g_len = np.zeros((188, 7), dtype=np.int32)
    g_dst = np.zeros((188, 1092), dtype=np.int32)
    g_lst = np.zeros((188, 1092), dtype=np.int32)
    g_cnt3[0] = 1
    r = 1
    for l in range(188):
        for k in range(6, 0, -1):
            modk = st[k + 1] - st[k]
            for j in range(st[k - 1], st[k]):
                i = st[k] + (3 * (j - st[k - 1]) + r) % modk
                g_dst[l, j] = i
                if g_cnt3[j] != 0:
                    pos = st[k - 1] + g_len[l, k]
                    g_lst[l, pos] = j
                    g_len[l, k] += 1
                    g_cnt3[i] += g_cnt3[j]
        r = (r * 2) % 2187
    assert int(g_cnt3[1092:].sum()) == 56574476596

    mul344 = pow(2, 344, 729)
    mul156 = pow(2, 156, 729)
    ks = np.arange(729)[:, None]
    ns = np.arange(729)[None, :]
    dft729 = np.exp(1j * 2.0 * math.pi * (ks * ns) / 729.0)
    n_arr = np.arange(729)

    def cphase(x: int, m: int) -> complex:
        rem = x % m
        if 2 * rem > m:
            rem -= m
        ang = 2.0 * math.pi * (rem / m)
        return complex(math.cos(ang), math.sin(ang))

    def eval_block3_fm(c0: int, idx: int) -> float:
        t = idx % N19
        r_idx = idx // N19
        v = np.zeros(1092, dtype=np.complex128)
        w = np.zeros(2187, dtype=np.complex128)
        v[0] = 1.0 + 0j
        xt = (c0 + t * MOD69) % MOD84
        for l in range(188):
            sh = (xt << (156 + l)) % MOD84
            for k in range(6, 0, -1):
                p = cphase(sh * (3 ** (6 - k)), MOD84)
                aa = st[k - 1]
                cnt = g_len[l, k]
                js = g_lst[l, aa : aa + cnt]
                is_ = g_dst[l, js]
                vals = v[js] * p
                if k == 6:
                    np.add.at(w, is_ - 1092, vals)
                else:
                    np.add.at(v, is_, vals)
        h = np.zeros(729, dtype=np.complex128)
        for i in range(2187):
            if i % 3 == 0:
                continue
            h[i % 729] += w[i] / g_cnt3[i + 1092]
        k_target = (r_idx * mul156) % 729
        return float(abs(np.sum(h * np.exp(1j * 2.0 * math.pi * k_target * n_arr / 729.0))) / 1458.0)

    def eval_block2_fv(x: int) -> np.ndarray:
        v = np.zeros(1092, dtype=np.complex128)
        w = np.zeros(2187, dtype=np.complex128)
        v[0] = 1.0 + 0j
        x90 = x % MOD90
        for l in range(188):
            sh = (x90 << (344 + l)) % MOD90
            for k in range(6, 0, -1):
                p = cphase(sh * (3 ** (6 - k)), MOD90)
                aa = st[k - 1]
                cnt = g_len[l, k]
                js = g_lst[l, aa : aa + cnt]
                is_ = g_dst[l, js]
                vals = v[js] * p
                if k == 6:
                    np.add.at(w, is_ - 1092, vals)
                else:
                    np.add.at(v, is_, vals)
        h = np.zeros(729, dtype=np.complex128)
        for i in range(2187):
            if i % 3 == 0:
                continue
            h[i % 729] += w[i] / g_cnt3[i + 1092]
        h_out = dft729 @ h
        return np.array([abs(h_out[(rr * mul344) % 729]) / 1458.0 for rr in range(729)])

    def eval_block1_rv(x: int) -> np.ndarray:
        x96 = x % MOD96
        tvs = np.arange(729, dtype=np.int64)
        v = np.zeros((1092, 729), dtype=np.complex128)
        w = np.zeros((1458, 729), dtype=np.complex128)
        v[0, :] = 1.0 + 0j
        r_step = 1
        p532 = pow(2, 532, 531441)
        for l in range(188):
            sh = (x96 << (532 + l)) % MOD96
            p6 = cphase(sh, MOD96)
            s6 = np.exp(1j * 2.0 * math.pi * ((tvs * p532) % 531441) / 531441.0)
            q6 = p6 * s6
            o0 = (r_step % 3 - 1) * 729
            p0 = r_step // 3
            for j in range(729):
                if j % 3 == 0:
                    continue
                wi = o0 + ((j + p0) % 729)
                w[wi, :] += v[363 + j, :] * q6
            if l + 1 < 188:
                for k in range(5, 0, -1):
                    pk = cphase(sh * (3 ** (6 - k)), MOD96)
                    stridek = (p532 * (3 ** (6 - k))) % 531441
                    sk = np.exp(1j * 2.0 * math.pi * ((tvs * stridek) % 531441) / 531441.0)
                    qk = pk * sk
                    aa = st[k - 1]
                    cnt = g_len[l, k]
                    js = g_lst[l, aa : aa + cnt]
                    is_ = g_dst[l, js]
                    np.add.at(v, is_, v[js, :] * qk[None, :])
            r_step = (r_step * 2) % 2187
            p532 = (p532 * 2) % 531441
        h_in = np.zeros((729, 729), dtype=np.complex128)
        for i in range(729):
            if i % 3 == 0:
                continue
            for jj in range(i, 2187, 729):
                ni = (jj % 3 - 1) * 729 + jj // 3
                h_in[i, :] += w[ni, :] / g_cnt3[1092 + jj]
        h_out = dft729 @ h_in
        e = np.abs(h_out[:243, :]) ** 2 + np.abs(h_out[243:486, :]) ** 2 + np.abs(h_out[486:, :]) ** 2
        qsum = np.sum(e**2, axis=0)
        return (qsum**0.25) / 1458.0

    with (RECEIPT / "peaks_top.tsv").open("r", encoding="utf-8-sig", newline="") as f:
        peak_lookup = {
            (r["panel"], int(r["class_i"])): (
                float(r["d_hi"]),
                0.5 * (float(r["cost_1_6_lo"]) + float(r["cost_1_6_hi"])),
            )
            for r in csv.DictReader(f, delimiter="\t")
        }

    cases = [
        ("96_0", 6249595, 9566.25, 1787.153305),
        ("rand96_12", 291775, *peak_lookup[("rand96_12", 291775)]),
        ("rand96_15", 11531397, *peak_lookup[("rand96_15", 11531397)]),
    ]
    print("Independent complex128 spot-check (Block 1 + 2 + 3):")
    for pid, idx, ref_d, ref_c16 in cases:
        c0 = panels[pid]
        x = c0 + idx * MOD69
        fm = eval_block3_fm(c0, idx)
        gm_imp = ref_d / (fm * (2.0**43))
        fv = eval_block2_fv(x)
        rv = eval_block1_rv(x)
        s4 = float(np.sum((fv * rv) ** 4))
        c16_py = SCALE_CONST * (ref_d**4) * s4
        ratio = c16_py / ref_c16
        print(
            f"  {pid:10s} i={idx:8d} d={ref_d:9.2f} fm*S={fm*S_FLOAT:10.1f} "
            f"gm_imp*S={gm_imp*S_FLOAT:10.1f} c16_py={c16_py:11.4f} "
            f"c16_ref={ref_c16:11.4f} ratio={ratio:.6f}"
        )
        assert abs(ratio - 1.0) < 1e-3, f"Spot-check mismatch for {pid}/{idx}: ratio={ratio}"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--spot-check", action="store_true", help="Run independent NumPy complex128 peak check")
    args = ap.parse_args()

    panels = verify_panels_list()
    verify_selftest()
    ge13_list, all_list, max_pk = verify_tables()

    print(
        f"PASS Global96-HealthCheck receipt audit: "
        f"n=20, median_ge13={statistics.median(ge13_list):.2f}, "
        f"mean_ge13={statistics.mean(ge13_list):.2f}, "
        f"max_ge13={max(ge13_list):.2f}, "
        f"mean_done={statistics.mean(all_list):.2f}, "
        f"max_peak_x6={max_pk:.2f}, "
        f"over_187105=5/20, verdict=STOP_LOSS_TRIGGERED"
    )
    if args.spot_check:
        run_spot_check(panels)
    return 0


if __name__ == "__main__":
    sys.exit(main())
