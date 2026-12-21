# A finite fourth-moment ledger for 18 panels

The [ledger](cross/ledger.tsv) tracks an unmasked continuous upper proxy on 18 fixed grids of 3^15 classes each. It uses the same panel labels as the earlier 670-class experiment, with a different domain and payment rule. Do not add the two totals.

| At the end of round 56 | Value |
|---|---:|
| Grid size | 258,280,326 classes |
| Accounted for, including 5,292 historical classes | 10,286,988 |
| Remaining | 247,993,338 |
| Accounted cost, outward rounded | [122962.808312, 122991.088493] |
| Room below the comparison value 187105 | 64113.911507 |
| Remaining weight | [2.885336, 2.886215] |

Each class has 729 base points. At each point, split the 729 first-block lifts into 243 triples by their index modulo 243. Let B be half the sum of the squared triple energies, with energy the sum of the three squared magnitudes. Use the second magnitude f₁ at the **same** base point. The last two magnitudes set d = 2⁴³ f₂ f₃ for the class. For conductor exponent j, mⱼ = 2·3^(j−28) − 1458·[j=96].

    Y = Σ (f₁⁴ B) over the 729 base points
    cost = (A ε / 6) mⱼ d⁴ Y
    weight = (mⱼ / m₉₆) (d / 16384)⁴

The cost endpoints in [raw.tsv](cross/raw.tsv) have a common multiplier A ε / (6·2^641). The supplied normalization histogram is read by [scale.py](scale.py). Bands use the upper endpoint of d, with 2^(b−1) < d_upper ≤ 2^b. Historical rows use b=0 as a marker. The accounted set includes 432 observations below the five upper bands as well as 10,281,264 nonhistorical rows in bands 10–14. Boundary refinements do not remove an already counted class.

A sufficient condition for this finite proxy is a remaining cost per unit weight of at most 22213.844022. **The check does not establish that condition.** No inference to all frequencies follows from the panel weights.

## Reproduce from this directory

Use Python 3.11+ with assertions enabled. The script recomputes the totals and the [backtest](cross/backtest.tsv) from supplied integer endpoints. It also checks per-panel counts, 1,438 boundary decisions and the strict comparison thresholds. The optional Lean run uses Lean 4.35.0-rc2 on PATH and checks 41 finite arithmetic statements in six files.

```sh
python3 -B verify.py
python3 -B verify.py --lean
```

For the optional membership check, download Global51-56-membership.zlib from the [ledger release](https://github.com/aaddbda/collatz-fourier-certificates/releases/tag/ledger-51-56-v1) into this directory. The verifier checks [its SHA-256](index.sha256) before decompressing it. Allow 1 GiB of free memory.

```sh
python3 -B verify.py --index Global51-56-membership.zlib --lean
```

The decompressed index has one byte per class in [panel order](cross/partitions.tsv), with position i ranging from 0 to 3^15−1 inside each panel. Byte 0 indicates an open class, 50 a historical class and 51–56 the first payment stage. The check compares each partition digest and counts all labels. The assignment, spectral endpoints, historical eligibility and real error bounds are external inputs. This package verifies the ledger and finite arithmetic only. It does not regenerate the original GPU streams or prove a density bound.

## Sampling diagnostic

Freeze panels 96_0, 96_2 and 96_5 and exclude the same historical list on both sides. On bands 10–14, the original estimate based on 2,496 measured rows was 19178.758362. The completed computation for the same 1,727,850 classes gives [26818.516271, 26824.578821]. The estimate falls 28.495% below the interval midpoint. In band 13 alone the shortfall was 54.868%. These are retrospective errors on the fixed panels.
