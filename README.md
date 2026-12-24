# Fourier certificates for finite Collatz models

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25567717.svg)](https://doi.org/10.5281/zenodo.25567717)

Reproducible integer experiments, finite-sample ledgers, and standalone Lean 4 moment identities for Collatz Fourier models.

> **Scope disclaimer.** Every empirical table in this repository is conditional on the supplied finite samples, weights, and error envelopes. None of these finite-sample bounds proves a density bound for unscanned frequency classes or resolves the Collatz conjecture. The Lean 4 modules in `Global74-88/lean/`, `FiniteMoments/`, and `Global22/` are independent of the numerical pipeline.

## Repository overview

| Track | Scope | Key summary | Verification |
|---|---|---|---|
| [Global96-HealthCheck](Global96-HealthCheck/README.md) ([中文](Global96-HealthCheck/README.zh-CN.md)) | 20-panel out-of-sample `j = 96` negative control (`STOP_LOSS_TRIGGERED`) | Random primitive `j = 96` stress test (`b >= 13`): **5/20 panels > `187,105`**, mean `196,680.26` vs median `80,411.88`, max `1,101,980.00` (`rand96_15`); [receipt & Windows v1.1 release](https://github.com/aaddbda/collatz-fourier-certificates/releases/tag/global96-healthcheck-v1) | `python3 -B Global96-HealthCheck/verify.py` (`--spot-check` for NumPy `complex128`) |
| [Global1–100](Global1-100/README.md) ([中文](Global1-100/README.zh-CN.md)) | 100-round milestone archive (`Global1–100`, 11-page [overview PDF](Global1-100/Global1-100-Overview-zh.pdf)) | Four-bin weighted collision & signed cross-term projection (`G98–100`): `L` gives `Q ≤ 84.873097234729` (main) / `84.869165479807` (control) vs line `84.874964360893...`, plus 81-point reflection witness on `win=6`; [full review zip & PDF](https://github.com/aaddbda/collatz-fourier-certificates/releases/tag/finite-fourier-1-100-v1) | `python3 -B Global1-100/verify.py` (exact rational audit + 13 `Init`-only Lean modules via `--lean`) |
| [Global74–88](Global74-88/README.md) ([中文](Global74-88/README.zh-CN.md)) | Finite conductor-96 experiments & negative controls (15 rounds, overlapping sets) | Shared-weight split (`G88`, 9/9 at 48 bins/doubling), mod-3 folding (`G86`, `2,810/386,146` direct fourth-lag checks), `G80 K=5` reference kernel, and counterexamples (`G75`, `G82`, `G87`, `G88`); [6 deduplicated archives](https://github.com/aaddbda/collatz-fourier-certificates/releases/tag/finite-fourier-74-88-v1) | `python3 -B Global74-88/verify.py --lean` (33 tables + 15 `Init`-only Lean modules) |
| [Global51–58](Global57-58/README.md) ([51–56](Global51-56/README.md), [57–58](Global57-58/README.md)) | Unmasked 18-panel ledger (`258,280,326` classes) | `15,024,012` accounted classes (`10,286,988` in 51–56 + `4,737,024` in 57–58), `243,256,314` open; cumulative cost `[123004.717801, 123033.016428]` vs comparison benchmark `187105` | Python replay + optional membership index + 41 Lean arithmetic checks |
| [FiniteMoments](FiniteMoments/) | Standalone `Init`-only Lean 4 modules (`Global61`, `Global69–71`) | Proves `4900 V³ ≤ (29 A V + 41 C)²` (`Global61.polynomialAll`), signed centering identities, cyclic quotient carries, and three-channel energy/minor identities | `python3 -B FiniteMoments/check.py --lean` (Lean 4.35.0-rc2) |
| [ShortSpectra](ShortSpectra/) | Six short transforms vs full transform on 12 fixed stress cases | Tests negative controls for dropping phases, signs, and carries | `python3 -B ShortSpectra/replay.py` (NumPy, g++ C++20, OpenMP) |
| [Global46–50](Global46-50/README.md) | Anchor comparisons and tail checks | Compares 434 and 373 anchors, checks the directed tail, and replays four supplemental first-moment estimates | Included in `bash verify.sh quick` |
| [Global18–45](#results-and-files) & [Global22](Global22/) | Fixed-sample fourth-moment benchmarks (`670` regular classes, `488,430` points) | Compresses two spectra while keeping frequency pairing across 20 bins at conductor exponents 94–96 | `bash verify.sh quick` / `full`; standalone Lean lemmas in `Global22/` |

The [updated round 57–58 index](https://github.com/aaddbda/collatz-fourier-certificates/releases/tag/ledger-57-58-v1) allows a class-by-class comparison with the [round 51–56 release](https://github.com/aaddbda/collatz-fourier-certificates/releases/tag/ledger-51-56-v1). Do not add the unmasked 18-panel ledger totals (`Global51–58`) to the earlier 670-class experiment (`Global18–45`).

## Reproduce

Use Python 3.11 or later, Bash and GNU sha256sum on little-endian Linux. Quick checks run in temporary directories and compare the resulting tables byte for byte.

```bash
bash verify.sh quick
```

Quick mode also checks the incremental ledger, file manifests and finite integer controls. The large membership indices and Lean replays are optional. For the optional Lean checks use the toolchain pinned in FiniteMoments. The short transform replay requires NumPy and g++ with C++20 and OpenMP. Append `--bench` to the second command to measure timing.

```bash
python3 -B Global96-HealthCheck/verify.py --spot-check
python3 -B Global1-100/verify.py --lean
python3 -B Global74-88/verify.py --lean
python3 -B FiniteMoments/check.py --lean
python3 -B ShortSpectra/replay.py
```

For the full moment generators in Global42–45, install g++ with C++20 and OpenMP, allow several GiB of temporary disk space and run the checks sequentially.

```bash
JOBS=8 bash verify.sh full
```

No downloads or GPU are needed. The optional floating search in Global43/propose.py is outside the verification path. The programs use Python assertions. Do not run with optimization enabled.

## Scope of the inputs

In the earlier 670-class experiment, **670 frequency classes** in 18 fixed panels each contain 729 base points (**488,430 points** total), grouped into 20 bins at conductor exponents 94–96.

[Global18](Global18/panels18.tsv) records 34 finite panels of 3¹⁵ candidates each. Of these, 18 regular panels retain 670 classes at d > 16384. The other 16 are directed stress tests with d > 8388608 and 1,643 retained classes. Only the regular classes enter the Fourier sample below. [check_links.py](check_links.py) checks class identities and shared tables across stages.

Both top-level modes check the recorded panel summaries. The optional raw search in `bash Global18/check.sh full` is separate. Run that command only in a fresh disposable copy on Linux with OpenMP and ample space for intermediate streams. It writes regenerated tables in place. A summary replay checks the recorded counts and intervals without re-enumerating excluded candidates.

[Global22](Global22/) contains stand-alone Lean lemmas on finite bin sums and centered second moments. To check them with the pinned Lean toolchain, run

```bash
(cd Global22 && lean First.lean && lean Math.lean)
```

These lemmas are independent of the data and do not certify the full numerical pipeline. The Python replay does not require Lean.

## Results and files

The table below compares approximations on the 670-class fixed sample (`Global18–45`). It is separate from the unmasked `Global51–58` ledger above.

| Experiment | Question | Fixed-sample upper endpoint |
|---|---|---:|
| [Global42](Global42/corr243.tsv) | Full mod-81 autocorrelation energy with 40 nonzero lags and the zero lag | 113,543.596011 |
| [Global43](Global43/routes.tsv) | Can 13 nonzero lags and the zero lag bound the mod-81 energy? | 180,728.834343 with step 22 and a nonnegative cosine kernel |
| [Global44](Global44/averages.tsv) | Can a class share a label recursion for 13 consecutive lags? | 185,857.410051 with a fixed Fejér kernel |
| [Global45](Global45/bills.tsv) | Can overlapping signed sums encode the same pairing? | 186,309.482908 with 12 normalized ternary layers |

These are different upper bounds on the same sample. Step 22 was selected using the sample. The 12-lag obstruction in [the completion table](Global43/certificates.tsv) concerns a relaxation with a common invertible step and two nonnegativity conditions. Realizability by actual words is not established.

The [peak cross-check](Global45/peak_spectral.tsv) uses class 273 at base point 239. Three evaluations of the consecutive-lag proxy overlap on [9088.586840, 9089.216302]. The separate 40-lag charge in Global43 uses a different proxy. Count the point once.

### Verification boundary

- Global42 recomputes the mod-81 and mod-243 weighted bounds. Full mode regenerates both integer correlation streams for the regular classes.
- Global43 checks the kernel inequalities at all 81 residues and the proposed completions. Full mode rebuilds the lag streams.
- Global44 compares class transforms and exact cyclic convolutions in five control classes. Class averaging alone can lose the signed pairing.
- Global45 replays the signed sums and checks integer rounding, the special point and the residual bounds. The full route rebuilds the 670-class transform and the five convolution inputs. The two copies of ref/conv.bin are identical compact integer fixtures.
- The sample lists, normalization histogram, external payment rules and the stated upstream error allowances are inputs. The benchmark 187105 is used only to compare approximations. The tables do not supply an analytic estimate for an unscanned region. There is no end-to-end Lean proof in this release.

See [the mathematical notes](METHODS.md) for conventions. AI tools assisted with derivation, implementation and testing. The reproducible evidence consists of the scripts, tables and checksums.

## License and citation

Licensed under the [Apache License 2.0](LICENSE). If you use these benchmarks or Lean 4 modules, please see [CITATION.cff](CITATION.cff).
