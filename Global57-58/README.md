# Two additional samples in the finite fourth-moment ledger

Rounds 57 and 58 extend the [round 56 ledger](../Global51-56/README.md) on the same 18 grids. Each sampled class contributes a charge summed over 729 base points. Only newly accounted classes enter [the ledger](ledger.tsv). Adding an earlier cumulative total or the separate 670-class comparison would double count data.

| Round | New classes | Incremental charge interval | Cumulative classes | Cumulative charge interval | Open classes |
|---|---:|---:|---:|---:|---:|
| 56 | — | — | 10,286,988 | [122962.808312, 122991.088493] | 247,993,338 |
| 57 | 4,718,592 | [41.795953, 41.814345] | 15,005,580 | [123004.604266, 123032.902838] | 243,274,746 |
| 58 | 18,432 | [0.113535, 0.113590] | 15,024,012 | [123004.717801, 123033.016428] | 243,256,314 |

The remaining margin under 187105 at the upper endpoint is **64071.983572**. The remaining weight lies in [2.265638, 2.266339]. A remaining cost per unit weight at most 28271.150785 would suffice for the strict comparison. That estimate is open. No extrapolation from these draws establishes a bound on unmeasured classes.

## What the samples cover

The selection band uses 256 < d_upper ≤ 512. It contained 19,145,016 open classes at the end of round 56. Each round sampled without replacement within each panel, using the remaining pool. Round 57 used 262,144 classes per panel and round 58 used 1,024. The original NumPy PCG64 seeds were 5701221 and 5801222. The panel weights and the within-panel counts differ across the population. The ledger charges observed classes without any expansion factor. There are still 14,407,992 open classes in this band.

- [Refined boundaries](edges57.tsv) give lower and upper endpoints scaled by 2^100. Of 843 initially ambiguous classes, 435 have refined upper endpoints at or below 256. All remain charged under the original selection rule.
- The full exploratory lists for 94_2 and 95_2 used pools of 838,975 and 733,411 classes after round 57. Each contains 1,024 of the round 58 sample. Their combined overlap cost is [0.004888523221, 0.004891010519]. This is a subset of the round 58 charge. The two full lists make **no additional contribution**. See [the split](overlap.tsv) and [pool counts](focus.tsv).

## Replay from this directory

Use Python 3.11 or newer with assertions enabled. Keep the sibling Global51-56 directory in place. The first command checks the aggregate ledger, boundary decisions, focus counts and cost splits. The second adds the Lean checks with the pinned toolchain.

```sh
python3 -B verify.py
python3 -B verify.py --lean
```

For class identities, download [Global51-58-membership.zlib](https://github.com/aaddbda/collatz-fourier-certificates/releases/download/ledger-57-58-v1/Global51-58-membership.zlib) here and allow about 1 GiB of free memory. The verifier checks the compressed SHA-256 before decoding. It reconstructs the two intermediate states and checks the existing round 56 panel digests. For an additional byte comparison, also download the [original round 56 index](https://github.com/aaddbda/collatz-fourier-certificates/releases/download/ledger-51-56-v1/Global51-56-membership.zlib) here.

```sh
python3 -B verify.py --index Global51-58-membership.zlib
python3 -B verify.py --index Global51-58-membership.zlib --previous Global51-56-membership.zlib --lean
```

The decoded index consists of 18 consecutive panels in [panel order](panels.tsv). Index i runs from 0 to 3^15−1 within each panel. Byte 0 means open, 50 historical, and 51 through 58 give the first accounting round. Clearing label 58 recovers round 57. Clearing 57 as well recovers round 56. For each new stage and panel, [draws.tsv](draws.tsv) records the SHA-256 of the sorted local indices encoded as unsigned little-endian 32-bit integers. The digests were generated directly from the original sample records. The full replay derives the same lists from the published index and checks all edge and overlap identities.

The small fixture focus.zlib contains two concatenated bitmaps under one zlib stream, in the order in focus.tsv. Each bitmap uses ceil(3^15 / 8) bytes with least-significant bit first and zero padding. Every set bit must have been open after round 57. The full replay intersects these bits with the round 58 labels.

## Endpoint arithmetic and evidence

Write m(j) = 2·3^(j−28) − 1458·[j=96]. On each side, sum the unweighted integers in draws.tsv with panel factor m(j). Multiply the resulting charge sum by 2^172 to put it in the units of [the previous raw totals](../Global51-56/cross/raw.tsv). Divide the weighted d4 sum by m(96)·2^204 to obtain the weight removed on that side. The lo_raw and hi_raw columns in overlap.tsv are weighted sums before the 2^172 shift. The ledger carries forward the unrounded totals and exact weight fractions. It rounds the cost only after multiplying by 355723497210153601 / (6·2^741) on the lower side and 355723497210153602 / (6·2^741) on the upper side. These scale bounds are checked in the [preceding verifier](../Global51-56/check.py).

The two Lean files check 67 declarations. Seven general lemmas use only standard Lean axioms. The remaining 60 arithmetic checks report no axioms. Several of those checks concern auxiliary cutoffs and stress tests. Their numerical inputs are supplied constants. The Lean files do not verify the sample generator, spectral error estimates, candidate lists or the GPU computation. The Python verifier checks consistency of the supplied endpoints and memberships. The global density question remains open.
