"""Read-only exact rational checks for the GitHub Global1-100 milestone archive.
Run with: python3 -B Global1-100/verify.py [--lean]
"""
import argparse
import csv
import hashlib
import os
import subprocess
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path

if not __debug__:
    raise SystemExit("Run without -O")

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)


def rows(path, **select):
    with open(path, encoding="utf-8", newline="") as f:
        return [
            r for r in csv.DictReader(f, delimiter="\t")
            if all(r[k] == str(v) for k, v in select.items())
        ]


def one(path, **select):
    r, = rows(path, **select)
    return r


def sums(p):
    return {
        fn: sha
        for sha, fn in (line.split("  ", 1) for line in Path(p).read_text(encoding="utf-8").splitlines() if line.strip())
    }


def check_manifest():
    hashes = sums("SHA256SUMS")
    for name, sha in hashes.items():
        assert Path(name).resolve().is_relative_to(ROOT), name
        assert hashlib.sha256(Path(name).read_bytes()).hexdigest() == sha, name
    print("PASS", len(hashes), "file hashes")


def check_historical():
    index = rows("rounds.tsv")
    assert [int(a["round"]) for a in index] == list(range(1, 101))
    a = rows("tables/G12/layers.tsv")
    assert [int(x["j"]) for x in a] == list(range(35, 97))
    assert min(F(x["covered_d"]) for x in a) >= F(1163, 1000)
    assert (1 << 21) - sum([140798, 1611434, 12534, 2514, 142767]) == 187105
    for t, n, c in [(16384, 18, 670), (8388608, 16, 1643)]:
        b = rows("tables/G18/summary18.tsv", T=t)
        assert len(b) == n and sum(int(r["classes"]) for r in b) == c
        assert all(int(r["bases"]) == 729 * int(r["classes"]) for r in b)
    g = one("tables/G58/goal.tsv")
    assert int(g["n"]) + int(g["open"]) == 18 * 3**15
    assert F(g["room"]) + F(g["cost_hi"]) == 187105
    print("PASS 100 rounds index and historical G12/G18/G58 arithmetic")


def norm(v):
    return 4 * sum(x * x for x in v) - sum(v) ** 2


def add(vs):
    return [sum(c) for c in zip(*vs)]


def audit(w, stop, pools, cap, line):
    idx = dict(win=w, stop=stop)
    groups = rows("tables/G99/groups.tsv", win=w, single=0)
    ranks = rows("tables/G99/ranks.tsv", win=w)
    assert len(groups) == len(ranks) == 31
    z, v, n = [], [], []
    for h, (b, r) in enumerate(zip(groups, ranks)):
        assert int(b["h"]) == int(r["h"]) == h
        u = [int(r[f"n{i}"]) for i in range(4)]
        assert sum(u) == int(r["n"]) == int(b["n"]) and min(u) >= 0
        z.append(int(b["z"]))
        n.append(sum(u))
        v.append([z[-1] * x for x in u])
    d = add(v[8:26])
    s = add(v[26:stop])
    allv = add([d, s])
    W = sum(allv)
    A = norm(d)
    B = norm(s)
    E = sum(n[h] * z[h] ** 2 for h in range(8, 26))
    d0 = 4 * d[0] - sum(d)
    s0 = 4 * s[0] - sum(s)
    assert 0 <= A <= 9 * E
    pm = one("tables/G100/premise.tsv", win=w)
    assert A == int(pm["energy"]) and (int(d0 > 0) - int(d0 < 0)) == int(pm["zero_sign"])
    if w == 6:
        assert d0 < 0 < s0
    J = 3 * B - (s0 * s0 if d0 * s0 <= 0 else 0)

    def passes(x, j=J):
        t = x * W * W - B - 9 * E
        return t >= 0 and 3 * t * t >= 36 * j * E

    p = one("tables/G100/projection.tsv", **idx, K=9)
    upper = F(p["upper"])
    eps = F(1, 10**12)
    assert passes(upper) and not passes(upper - eps) and upper < cap
    assert passes(cap, 3 * B) == (w == 0)
    chi = F(norm(allv), W * W)
    r = one("tables/G100/summary.tsv", **idx)
    assert chi <= F(r["chi"]) < chi + eps and chi <= upper
    within = sum(norm(t) for t in v[8:stop])
    cross = []
    for i in range(8, stop):
        for j in range(i + 1, stop):
            cross.append(norm(add([v[i], v[j]])) - norm(v[i]) - norm(v[j]))
    assert within + sum(cross) == norm(allv)
    if w == 6:
        assert F(within + sum(max(0, x) for x in cross), W * W) > cap
    tail = sum(j * y for j, y in enumerate(v[30]))
    den = 3 * sum(map(sum, v))
    assert tail == int(pm["top"])
    a = 112 if stop == 30 else 87
    assert F(a, 1000) ** 2 >= 5 * cap
    rho = (tail + F(3000 - a, 2000) * W) / den
    assert rho >= F(2, 5) and rho <= (tail + sum(j * y for j, y in enumerate(allv))) / den
    now = one("tables/G100/compact_result.tsv", **idx, pools=pools)
    old = one("tables/G99/compact_result.tsv", **idx, pools=pools)
    assert all(F(now[k]) == F(old[k]) for k in ("exactQ", "exactC", "exact40"))
    eta = F(108 * 3678054560 * 48**3 * 1601, 3816662031 * 1600 * (1 << 233))
    Q = F(now["exactC"]) - eta * rho * den
    assert Q == F(now["exactQ"]) and Q <= F(now["joint"]) < Q + eps
    assert F(now["rho_lo"]) <= rho < F(now["rho_lo"]) + eps
    if w == 0:
        assert Q < line and (Q < F("84.87")) == (stop == 29)
        assert F(now["joint_margin"]) <= line - Q < F(now["joint_margin"]) + eps
        assert (F(now["exact40"]) < line) == (stop == 29)
    else:
        m = one("tables/G100/witness.tsv", **idx)
        local = {(int(x["k"]), int(x["j"])): x for x in rows("tables/G100/local.tsv")}
        seen = set()
        steps = defaultdict(list)
        mutated = [t.copy() for t in v]
        for mv in rows("tables/G100/moves.tsv"):
            key = (int(mv["k"]), int(mv["j"]))
            h = int(mv["h"])
            assert h in (24, 25) and key not in seen
            seen.add(key)
            src = local[key]
            x, y = int(mv["a"]), int(mv["new"])
            assert int(src["a"]) == x and int(src["h"]) == h
            assert int(groups[h]["lo"]) <= y <= int(groups[h]["hi"])
            assert y * y >= int(src["b"]) ** 2 + int(src["c"]) ** 2
            steps[h, int(mv["t"])].append((x, y))
            for num, digit, sign in [(x, "old_digit", -1), (y, "new_digit", 1)]:
                j = (num >> (num.bit_length() - 11)) & 3
                assert j == int(mv[digit])
                mutated[h][j] += sign * z[h]
        assert len(local) == 614 and len(seen) == 81 and len(steps) == 27
        for pts in steps.values():
            assert len(pts) == 3
            for power in (1, 2):
                assert sum(x**power - y**power for x, y in pts) == 0
        for h in (24, 25):
            assert sorted(mutated[h]) == sorted(v[h])
        nxt = add(mutated[8:stop])
        assert F(norm(nxt), W * W) == F(m["after"]) and F(m["after"]) > cap
        assert norm(add(mutated[8:26])) <= 9 * E and 4 * add(mutated[8:26])[0] > sum(d)
        assert F(tail + sum(j * y for j, y in enumerate(nxt)), den) >= F(m["rho_lo"]) > F(2, 5)
    print(f"PASS win {w} pools {pools} chi <= {r['chi']} projection <= {p['upper']} Q <= {now['joint']}")


def check_lean():
    lean_rows = rows("LEAN.tsv")
    for lr in lean_rows:
        mod = ROOT / lr["module"]
        assert mod.is_file(), mod
        assert hashlib.sha256(mod.read_bytes()).hexdigest() == lr["sha256"], mod
        res = subprocess.run(["lean", mod.name], cwd=mod.parent, capture_output=True, text=True)
        if res.returncode != 0:
            raise SystemExit(f"FAIL lean {lr['module']}:\n{res.stdout}\n{res.stderr}")
    print(f"PASS {len(lean_rows)} standalone Lean 4 modules")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lean", action="store_true", help="Also type-check all 13 Init-only Lean modules")
    args = ap.parse_args()
    check_manifest()
    check_historical()
    lim = {r["rule"]: F(r["exact"]) for r in rows("tables/limits.tsv")}
    line = min(lim["679/8"], lim["1.0116%"])
    fees = {r["rule"]: F(r["exact"]) for r in rows("tables/G98/fees.tsv")}
    assert line == fees["ref"] * F(1010116, 1000000)
    assert fees["new"] < fees["previous"] < fees["contract_40"] < line < fees["coarse_0_2_1"] < lim["U136.62"]
    print("PASS limits and Global98 fee ordering")
    for win in (0, 6):
        audit(win, 30, 11, F(1, 400), line)
        audit(win, 29, 14, F(3, 2000), line)
    if args.lean:
        check_lean()
    print("PASS finite checks only. No deduction for unobserved windows.")


if __name__ == "__main__":
    main()
