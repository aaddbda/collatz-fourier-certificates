# Finite Collatz Fourier experiments, rounds 74–88

These experiments study weighted polynomial estimates at ternary conductor exponent 96. The data come from fixed, partly overlapping sets of frequency classes. Every bound applies only to the supplied lists, weights, error envelopes, and historical balances. Samples are heavily reused across rounds and cannot be summed as new coverage. The global estimate for unscanned classes (remaining benchmark `187,105`) remains open, and these results do not resolve the Collatz conjecture.

For the Chinese overview, see [README.zh-CN.md](README.zh-CN.md).

## Separating the shared weight (Global88)

For nine directions, let hⱼ be the protected second-block square, H = Σhⱼ, m the class weight, and μ the maximum class weight in its bin. The protected directional polynomial Pⱼ is nonnegative after the constant and rounding terms are included. Thus

```text
m(2H + 9hⱼ)Pⱼ ≤ (2mH + 9μhⱼ)Pⱼ ≤ μ(2H + 9hⱼ)Pⱼ.
```

Keeping m on the shared term saves exactly 2(μ − m)HPⱼ per direction relative to replacing the whole weight by the bin maximum. Dropping the constant invalidates the nonnegativity assumption.

| Fixed set | Full kernel | Whole weight rounded up, 24 bins/doubling | Shared term retained, 24 bins/doubling | Shared term retained, 48 bins/doubling | Local lower limit |
|---|---:|---:|---:|---:|---:|
| C | 3.768016676 | 3.817955962 | 3.784377017 | 3.775644256 | 3.829213878 |
| E | 3.775314484 | 3.825997392 | 3.791993989 | 3.783182223 | 3.963407614 |
| F30 | 3.170671206 | 3.182042441 | 3.174279599 | 3.171622266 | 3.287891551 |

All three full sets passed their local limits. With 24 bins per doubling, the high-score halves of C and E exceeded the historical 3.9 threshold (`3.905806725` and `3.904606352`). The follow-up 48-bin test passed all six half-set thresholds (9/9 band checks in [tables/G88-bands.tsv](tables/G88-bands.tsv)). These data still require first-block responses.

## Related checks and negative results

- **Global80** evaluates a signed cubic and linear combination on 10,256 classes (`2,492,208` triples) using a rolling five-digit prefix ([tables/G80-checks.tsv](tables/G80-checks.tsv), [tables/G80-timing.tsv](tables/G80-timing.tsv)). It remains the reference lossless kernel.
- **Global82** gives two finite counterexamples (`L` and `P`, 19,683 classes each, 27 shared) to using `3.8` as a universal threshold ([tables/G82-result.tsv](tables/G82-result.tsv)). Their lower endpoints (`3.83531`, `3.85968`) exceed `3.8` while still passing their actual local limits.
- **Global84–86** use nine-slot cyclic correlation, sector guards, and mod-3 folding to reduce direct fourth-lag evaluations to `2,810 / 386,146` designated groups (`0.728%`), retaining all `2,716` true peaks ([tables/G86-costs.tsv](tables/G86-costs.tsv), [tables/G86-intervals.tsv](tables/G86-intervals.tsv)). The remaining `1,007,378` groups still use the reference kernel. This count measures a single operation, not full end-to-end speedup.
- **Global87** found that all tested proper conductor truncations at the original weights missed the 5% target ([tables/G87-dc.tsv](tables/G87-dc.tsv)). Moving the zero-lag factor into the response helped on the initial sets but missed by up to `34.12%` on the historical `F30` stress batch ([tables/G87-stress.tsv](tables/G87-stress.tsv)).
- **Global88** found substantial signed cancellation. A nine-direction mean can underestimate the true payment, and the worst tested relative error in an `F30` mod-9 residue block was `9.24%` ([tables/G88-stability.tsv](tables/G88-stability.tsv)).

## Directory layout

- [tables/](tables/) — 33 compact TSV summary tables mapped to their source archives in [TABLES.tsv](TABLES.tsv).
- [lean/](lean/) — 15 standalone `Init`-only Lean 4 algebra modules (`Algebra74.lean`–`Algebra88.lean`) pinned to `leanprover/lean4:v4.35.0-rc2` and indexed in [LEAN.tsv](LEAN.tsv). They prove local algebraic identities only; they do not formalize the full numerical pipeline or error analysis.
- [ASSETS.tsv](ASSETS.tsv) — filenames, byte sizes, member counts, and SHA-256 digests of the six deduplicated release archives.
- [verify.py](verify.py) — standard-library verifier checking table/Lean digests, exact rational bounds, optional Lean compilation (`--lean`), and optional archive verification (`--archives`).
- [SHA256SUMS](SHA256SUMS) — SHA-256 manifest for all files under `Global74-88/`.

## Quick local replay

From the repository root:

```bash
python3 -B Global74-88/verify.py
python3 -B Global74-88/verify.py --lean
```

To also verify downloaded release archives:

```bash
python3 -B Global74-88/verify.py --archives /path/to/downloaded/assets
```

Use Python 3.11+ with assertions enabled (do not pass `-O`). The `--lean` check requires the Lean toolchain pinned in [lean/lean-toolchain](lean/lean-toolchain) (`leanprover/lean4:v4.35.0-rc2`).

## Release archives

The six deduplicated review archives and their `SHA256SUMS` are published in the [finite-fourier-74-88-v1 release](https://github.com/aaddbda/collatz-fourier-certificates/releases/tag/finite-fourier-74-88-v1). Extract each archive into its own directory. `Global76-review.zip` includes its sibling `Global75/` dependency. Use the corrected `Global82-86-review.zip` bundle for the physical phase exponent `532` (the exponent `580` in seed generation includes 48 fixed-point bits).

| Archive | Bytes | SHA-256 | Standard check after extraction |
|---|---:|---|---|
| `Global74-review.zip` | 460,534 | `4335d831f33773e839d25867d742aea7f370489f279af13961e0da54daf11131` | In `Global74` run `python3 -B check_all.py --lean` |
| `Global76-review.zip` | 14,684,034 | `a52fa87191ed02812df31c3a36fe8aa99118943f7663e2e02a4b7c2b1b1e0018` | In `Global75` and `Global76` run `python3 -B verify.py --lean` separately |
| `Global77-81-review.zip` | 54,229,397 | `239a8e4e5a65f8a480fbcf6efdf18989f3eb3184985a5f8bb2f2afb85556679b` | Run `python3 -B check.py --lean` at the extracted root |
| `Global82-86-review.zip` | 58,234,237 | `929c658d00404a1d31857a14538a36a9b0a1faa1358834280c1a02e2efb45cb8` | Run `python3 -B check.py --lean` at the extracted root |
| `Global87-review.zip` | 5,869,958 | `7f5bf28167edac2f4c8ac960247a5178c804492b628f54fcaf19cef32244f6c7` | In `Global87` run `bash check87.sh` |
| `Global88-review.zip` | 4,596,356 | `41c241cde21e95ae4b18d96dd75cab8d61f5a6544a0a2418d97dfec6bf109beb` | In `Global88` run `bash check88.sh` |

The standard checks replay saved integers and local Lean statements; they do not regenerate all numerical streams. Reference environment: Python 3.12, NumPy, and Lean `4.35.0-rc2`. Native rebuilds use Linux x86-64 with AVX2, `g++` C++20, OpenMP, and GMP.
