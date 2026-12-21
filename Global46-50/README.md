# Conditional moments and finite threshold tests

This directory checks the transition from individual frequency classes to conditional totals. The regular sample starts with 670 retained classes in 18 panels. The directed tail is a separate test. Neither sample provides an all-frequency bound.

## Run the compact checks

From this directory on Linux, use Python 3.11+, Bash and GNU coreutils. For the second command use Lean 4.35.0-rc2 on PATH or set LEAN_BIN to its absolute path.

```sh
bash verify.sh
WITH_LEAN=1 bash verify.sh
```

The first command checks the [cross-round identities](verify_bridge.py), the [fourteen initial payments](Global50/receipts.tsv), and the [four supplemental results](supplement/supplement.tsv). It generates the supplemental Lean statements and three tables in temporary storage and compares them byte for byte. The second command also checks eight Lean files. Of 33 axiom reports, 31 report no dependencies. The threshold and cap lemmas use propext and Quot.sound.

For the extended replay, download the [tables and generators](https://github.com/aaddbda/collatz-fourier-certificates/releases/tag/conditional-46-50-v1) to a **separate** directory. Check the [archive hash](extended.sha256), extract the archive, then run `WITH_LEAN=1 bash verify_all.sh` in its Global46-50 directory. This additionally runs all five quick checks using supplied spectra and other numerical inputs.

## What the checks establish

1. In [Global46](Global46/influence.tsv), removing two influential classes reverses the sign in all six tested kernels. All classes remain in the reported sums. The nonnegative step bound for (df₁)⁴ includes the excess above its last threshold. A finite support list cannot justify dropping that excess elsewhere.
2. In [Global47](Global47/focus.tsv), the directed energy filter leaves 118 base points. A 27-lag test rules out 115. The remaining three are recorded individually. The regular-panel calculation keeps the frequency pairing.
3. In [Global48](Global48/tags.tsv) and [Global49](Global49/upper.tsv), the same residues and upper bands are tracked across sums. Reducing the retained labels modulo 3⁸³ gives 462 distinct triples. Of these, 28 are handled directly and 434 use conditional estimates.
4. In [Global50](Global50/support.tsv), 317 triples and 56 groups of nine cover 317 + 3·56 = 434 triples, or 1,302 class slots. These include the added members of the groups. The 373 anchors are supplied inputs to the compact check. The 28 direct groups contribute 18214.400210 once, with rounding performed after accumulation.

For each low triple use the band of its maximum Q = d⁴. The four bands split at 2⁵⁶, 2⁵⁷, 2⁵⁸, 2⁵⁹ and 2⁶⁰. The other factor is the sum of f₁⁴ B over the 729 base points, evaluated at the same frequency. The mixed calculation keeps the first two bands and applies Cauchy to the last two together.

| Low-group statistic | 434 anchors | 373 anchors |
|---|---:|---:|
| Three first-moment bins | 109829.717859 | 109829.774402 |
| Mixed calculation | 99695.009191 | 99695.076844 |
| Four first-moment bins | 97049.054766 | 97049.080003 |

The [nine-element calculation](Global50/nine.py) subtracts an **upper** error bound when forming a lower endpoint. The [regression](supplement/recheck.py) covers all 392 nonempty masks. In 224 cases an intermediate error input differs from the earlier convention, while the final integer lower endpoints agree in every case.

These are alternative finite upper estimates using supplied support, moment and error data. Do not add the amounts to the later unmasked ledger. The Lean statements check specific inequalities and arithmetic on supplied integers. They do not certify the original spectral generators or the missing global support estimate.
