# Fourier certificates for finite Collatz models

Reproducible integer experiments on **670 frequency classes** in 18 fixed panels. Each class contains 729 base points. The question is how much of a weighted fourth moment survives when one compresses the two spectra while keeping the frequency pairing.

The sample has 488,430 points, grouped into 20 bins at conductor exponents 94–96. Every result below is conditional on the supplied sample, weights and error envelopes. A bound on this sample does **not** prove a density bound for unscanned classes or resolve the Collatz conjecture.

## Additional finite experiments

- [Global46–50](Global46-50/README.md) compares 434 and 373 anchors, checks the directed tail and replays four supplemental first-moment estimates.
- [Global51–56](Global51-56/README.md) tracks 10,286,988 accounted classes in 18 fixed grids, with a retrospective sampling check and 41 optional Lean arithmetic checks. Its unmasked ledger is separate from the 670-class comparison below.
- [Global57–58](Global57-58/README.md) adds 4,737,024 distinct classes to that ledger. The [updated index](https://github.com/aaddbda/collatz-fourier-certificates/releases/tag/ledger-57-58-v1) allows a class-by-class comparison with the round 56 release. There are 243,256,314 classes still open.
- [FiniteMoments](FiniteMoments/) checks a power-sum inequality, signed identities and cyclic carries from Global61 and Global69–71. The four Lean modules are independent of the sample.
- [ShortSpectra](ShortSpectra/) compares six short transforms with a full transform on twelve fixed stress cases. Negative controls test the effect of dropping phases, signs and carries.

## Reproduce

Use Python 3.11 or later, Bash and GNU sha256sum on little-endian Linux. Quick checks run in temporary directories and compare the resulting tables byte for byte.

```bash
bash verify.sh quick
```

Quick mode also checks the incremental ledger, file manifests and finite integer controls. The large membership indices and Lean replays are optional. For the optional Lean checks use the toolchain pinned in FiniteMoments. The short transform replay requires NumPy and g++ with C++20 and OpenMP. Append `--bench` to the second command to measure timing.

```bash
python3 -B FiniteMoments/check.py --lean
python3 -B ShortSpectra/replay.py
```

For the full moment generators in Global42–45, install g++ with C++20 and OpenMP, allow several GiB of temporary disk space and run the checks sequentially.

```bash
JOBS=8 bash verify.sh full
```

No downloads or GPU are needed. The optional floating search in Global43/propose.py is outside the verification path. The programs use Python assertions. Do not run with optimization enabled.

## Scope of the inputs

[Global18](Global18/panels18.tsv) records 34 finite panels of 3¹⁵ candidates each. Of these, 18 regular panels retain 670 classes at d > 16384. The other 16 are directed stress tests with d > 8388608 and 1,643 retained classes. Only the regular classes enter the Fourier sample below. [check_links.py](check_links.py) checks class identities and shared tables across stages.

Both top-level modes check the recorded panel summaries. The optional raw search in `bash Global18/check.sh full` is separate. Run that command only in a fresh disposable copy on Linux with OpenMP and ample space for intermediate streams. It writes regenerated tables in place. A summary replay checks the recorded counts and intervals without re-enumerating excluded candidates.

[Global22](Global22/) contains stand-alone Lean lemmas on finite bin sums and centered second moments. To check them with the pinned Lean toolchain, run

```bash
(cd Global22 && lean First.lean && lean Math.lean)
```

These lemmas are independent of the data and do not certify the full numerical pipeline. The Python replay does not require Lean.

## Results and files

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
