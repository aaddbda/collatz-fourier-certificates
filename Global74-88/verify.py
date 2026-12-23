"""Verify Global74-88 manifests, summary tables, rational bounds, and optional Lean modules."""
import csv
import hashlib
import re
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent
STD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def read_tsv(rel_path: str) -> list[dict[str, str]]:
    with (ROOT / rel_path).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def check_manifests() -> None:
    trows = read_tsv("TABLES.tsv")
    assert len(trows) == 33, f"expected 33 tables, got {len(trows)}"
    for r in trows:
        p = ROOT / r["copy"]
        assert p.is_file(), f"missing table {p}"
        got = sha256(p)
        assert got == r["sha256"], f"SHA-256 mismatch for {r['copy']}: {got} != {r['sha256']}"
    print(f"PASS {len(trows)} summary table SHA-256 digests")

    lrows = read_tsv("LEAN.tsv")
    alg_rows = [
        r for r in lrows
        if not r["duplicate_of"] and Path(r["module"]).name.startswith("Algebra")
    ]
    assert len(alg_rows) == 15, f"expected 15 unique Algebra*.lean modules, got {len(alg_rows)}"
    actual_names = sorted(p.name for p in (ROOT / "lean").glob("*.lean"))
    expected_names = sorted(Path(r["module"]).name for r in alg_rows)
    assert actual_names == expected_names, f"Lean file set mismatch: {actual_names} != {expected_names}"
    for r in alg_rows:
        name = Path(r["module"]).name
        p = ROOT / "lean" / name
        got = sha256(p)
        assert got == r["sha256"], f"SHA-256 mismatch for lean/{name}: {got} != {r['sha256']}"
    print(f"PASS {len(alg_rows)} standalone Algebra74-88 Lean module SHA-256 digests")


def check_tables() -> None:
    # Global88 shared-weight separation lift table
    lift = read_tsv("tables/G88-lift.tsv")
    assert len(lift) == 6, len(lift)
    expected_pairs = {(c, g) for c in ("C", "E", "F30") for g in ("local", "historical")}
    assert {(r["case"], r["goal"]) for r in lift} == expected_pairs
    for r in lift:
        common3 = int(r["common3"])
        directed3 = int(r["directed3"])
        triple = int(r["triple"])
        den3 = int(r["den3"])
        tnum = int(r["target_num"])
        tden = int(r["target_den"])
        assert common3 + directed3 == triple, (r["case"], r["goal"])
        assert triple * tden < den3 * tnum, (r["case"], r["goal"])
    print("PASS G88-lift.tsv (6 exact rational checks)")

    # Global88 24/48-bin half-set bands
    bands = read_tsv("tables/G88-bands.tsv")
    assert len(bands) == 18, len(bands)
    for r in bands:
        target = Fraction(r["target"])
        lhs = int(r["num"]) * target.denominator
        rhs = int(r["den"]) * target.numerator
        ok = int(r["ok"])
        assert ok in (0, 1)
        assert (lhs <= rhs) == (ok == 1), (r["case"], r["rate"], r["band"])
        if r["rate"] == "48":
            assert ok == 1, (r["case"], r["rate"], r["band"])
        if r["rate"] == "24" and r["band"] == "0" and r["case"] in ("C", "E"):
            assert ok == 0, (r["case"], r["rate"], r["band"])
    print("PASS G88-bands.tsv (18 exact rational band checks; 9/9 at 48 bins)")

    # Global82 dense threshold counterexamples
    g82 = read_tsv("tables/G82-result.tsv")
    assert len(g82) == 2 and {r["case"] for r in g82} == {"L", "P"}
    for r in g82:
        assert r["passes14"] == "1", r["case"]
        assert r["passes_cap"] == "1", r["case"]
        assert r["B_ok"] == "0", r["case"]
    print("PASS G82-result.tsv (L and P pass local limits, fail historical 3.8)")

    # Global80 rolling-prefix reference kernel
    g80 = read_tsv("tables/G80-checks.tsv")
    assert len(g80) == 4 and {r["tag"] for r in g80} == {"k5", "k12", "k14", "k16"}
    for r in g80:
        assert int(r["triples"]) == 2492208, r["tag"]
        assert int(r["matched"]) == 6, r["tag"]
        assert int(r["min_D_slack"]) > 0, r["tag"]
    print("PASS G80-checks.tsv (4 tags, 2,492,208 triples each)")

    # Global86 mod-3 folded costs
    g86 = [r for r in read_tsv("tables/G86-costs.tsv") if r["mode"] == "fold"]
    assert len(g86) == 3 and {r["case"] for r in g86} == {"P", "C", "L"}
    assert sum(int(r["n"]) for r in g86) == 386146
    assert sum(int(r["direct"]) for r in g86) == 2810
    assert sum(int(r["peaks"]) for r in g86) == 2716
    for r in g86:
        assert int(r["num"]) < Fraction(r["limit"]) * int(r["den"]), r["case"]
    print("PASS G86-costs.tsv (fold mode: 2,810/386,146 direct, 2,716 peaks)")

    # Global87 stress batch
    g87 = read_tsv("tables/G87-stress.tsv")
    assert len(g87) == 48, len(g87)
    orig = [r for r in g87 if r["method"] == "orig"]
    assert orig and all(r["pass5"] == "0" for r in orig)
    moved = [r for r in g87 if r["method"] == "moved"]
    assert moved
    worst = max(moved, key=lambda r: abs(float(r["err"])))
    assert (worst["case"], worst["pct"], worst["item"], worst["lag"]) == ("F30", "15", "H", "4"), worst
    assert float(worst["err"]) > 34.12, worst
    print("PASS G87-stress.tsv (48 rows, all orig fail 5%, worst moved F30 15% H lag 4 > 34.12%)")


def check_lean() -> None:
    lean_dir = ROOT / "lean"
    axiom_re = re.compile(r"depends on axioms: \[(.*)\]")
    files = sorted(lean_dir.glob("Algebra*.lean"))
    assert len(files) == 15, len(files)
    for p in files:
        res = subprocess.run(
            ["lean", "-j2", "-DwarningAsError=true", p.name],
            cwd=lean_dir,
            capture_output=True,
            text=True,
            check=True,
        )
        out = (res.stdout or "") + "\n" + (res.stderr or "")
        for bad in ("sorryAx", "Lean.ofReduceBool", "Lean.trustCompiler"):
            assert bad not in out, f"forbidden axiom {bad} in {p.name}"
        for line in out.splitlines():
            m = axiom_re.search(line)
            if m:
                used = {x.strip() for x in m.group(1).split(",") if x.strip()}
                extra = used - STD_AXIOMS
                assert not extra, f"non-standard axioms {extra} in {p.name}: {line}"
        print(f"PASS lean/{p.name}")


def check_archives(arch_dir: Path) -> None:
    arows = read_tsv("ASSETS.tsv")
    assert len(arows) == 6, len(arows)
    for r in arows:
        p = arch_dir / r["file"]
        assert p.is_file(), f"missing archive {p}"
        size = p.stat().st_size
        assert size == int(r["bytes"]), f"size mismatch for {r['file']}: {size} != {r['bytes']}"
        got = sha256(p)
        assert got == r["sha256"], f"SHA-256 mismatch for {r['file']}: {got} != {r['sha256']}"
        print(f"PASS archive {r['file']} ({size} bytes)")


def main() -> None:
    if not __debug__:
        raise RuntimeError("Run with assertions enabled (do not pass -O)")
    args = sys.argv[1:]
    run_lean = "--lean" in args
    arch_dir = None
    if "--archives" in args:
        idx = args.index("--archives")
        if idx + 1 >= len(args):
            raise SystemExit("Usage: verify.py [--lean] [--archives DIR]")
        arch_dir = Path(args[idx + 1])

    check_manifests()
    check_tables()
    if run_lean:
        check_lean()
    if arch_dir is not None:
        check_archives(arch_dir)


if __name__ == "__main__":
    main()
