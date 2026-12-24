# Global1–100: From Outer Positive Parts to Four-Bin Weighted Collisions

Milestone archive for 100 rounds of finite Collatz Fourier experiments (`Global1` through `Global100`, compiled 2026-12-24).

> **Scope disclaimer.** Every empirical table in this directory is conditional on the supplied finite windows, weights, and upstream error envelopes. The two audited windows (`win=0` = continuous block `L`, `win=6` = leave-window calibration stress test) both depend on outputs of the full 188-step recursion. Nothing here proves a uniform bound for unobserved frequencies, establishes the `180,299` bound, or resolves the Collatz conjecture. The 13 Lean 4 modules under `lean/` (`import Init` only) prove standalone algebraic and numeric lemmas independent of the full numerical pipeline.

- **Chinese summary:** [README.zh-CN.md](README.zh-CN.md)
- **11-page Chinese overview PDF (inline preview & release asset):** [Global1-100-Overview-zh.pdf](Global1-100-Overview-zh.pdf)
- **Full review bundle (23.3 MB, all 100 round READMEs, `Review93-97`, `Global98–100` source & scripts):** [`Global1-100-Review.zip` on release `finite-fourier-1-100-v1`](https://github.com/aaddbda/collatz-fourier-certificates/releases/tag/finite-fourier-1-100-v1)
- **Archival docs:** [INDEX.md](INDEX.md) · [REVIEW.md](REVIEW.md) · [VERIFY.md](VERIFY.md) · [rounds.tsv](rounds.tsv) · [ASSETS.tsv](ASSETS.tsv) · [LEAN.tsv](LEAN.tsv)

## Three benchmarks that must not be mixed

| Value | Scope | What it controls |
|---:|---|---|
| `187105` | Global sufficient target (`Global12`) | Uncovered pointwise positive-part total under historical premises |
| `64071.983572` | 18 regular panels (`Global58`) | Reference margin on the fixed 18-panel member list (upper endpoint) |
| `84.874964360893...` | Continuous window `L` (`Global98–100`) | Unread joint fee line `min(679/8, 1.010116 * Q_0)` for this pricing scheme |

## Global98–100 headline results (exact rational audit)

In `Global98–100`, each grid cell is split into four equal quarters scored `0, 1, 2, 3`, and the unread fee `Q` is bounded via the weighted share `ρ`, the dense squared norm `A = 4Σ(v_j^D)^2 - (W^D)^2`, the point-weight square sum `E`, and the signed cross-term projection with direction indicator `d_0 = e·D`.

| Window / plan (`pools`) | `χ` upper end | Projection `χ` bound | Cap `τ` | `ρ` lower bound | `Q` upper bound |
|---|---:|---:|---:|---:|---:|
| `L` (`win=0`, `30 / 11`) | `0.000359792503` | `0.000833611904` | `0.0025` | `42.0029%` | `84.873097234729` |
| `L` (`win=0`, `29 / 14`) | `0.000089091437` | `0.000502090896` | `0.0015` | `41.0375%` | `84.869165479807` |
| `win=6` (`30 / 11`) | `0.001931204207` | `0.002340178294` | `0.0025` | `40.4389%` | `53.257795536629` |
| `win=6` (`29 / 14`) | `0.001376329352` | `0.001485641671` | `0.0015` | `40.0685%` | `53.244096701488` |

*Both `win=0` plans clear the exact line `84.874964360893...`. Window `6` is a leave-window stress test on the unread portion only.*

### Key negative controls preserved

- **Energy moments alone are insufficient (`Global99`):** integer rearrangements preserving counts, energy first/second moments, and capacities still drive `ρ` down to `~19.66%` (`L`) and `~14.41%` (`win=6`).
- **Within-group collisions alone are insufficient (`Global100`):** an explicit 81-point, 27-step integer reflection inside groups 24 and 25 preserves capacities, sums, squared sums, and per-group rank multisets, keeps `ρ ≥ 40%`, and still pushes `win=6` `χ` above both caps (`0.0025` and `0.0015`).

## Reproduce

Run from the repository root (Python 3.10+, standard library only, keep assertions enabled — do not pass `-O`):

```bash
(cd Global1-100 && sha256sum --quiet -c SHA256SUMS)
python3 -B Global1-100/verify.py
```

Optional standalone Lean 4 check (uses `leanprover/lean4:v4.35.0-rc2`, `import Init` only):

```bash
python3 -B Global1-100/verify.py --lean
```

For full per-round reconstruction (`Review93-97/check-all.sh`, `Global98/check98.sh`, `Global99/check99.sh`, `Global100/check100.sh`, and C++20/OpenMP rebuild of streams `0.bin` and `6.bin`), download [`Global1-100-Review.zip`](https://github.com/aaddbda/collatz-fourier-certificates/releases/tag/finite-fourier-1-100-v1) and follow [VERIFY.md](VERIFY.md).
