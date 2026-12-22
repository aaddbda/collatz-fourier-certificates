# Six short transforms for a finite Collatz word model

This experiment compares two ways to evaluate the same grouped fourth powers. The transform identities follow from cyclic correlation and character orthogonality. The contribution here is a reproducible implementation with checks on the phases, mixed signs and cost in a specific finite model.

## Replay

From this directory use Python 3.11 or newer, NumPy (tested with 2.5.4), g++ with C++20 and OpenMP on little-endian Linux. Use ordinary Python with assertions enabled. No external archive or network access is needed. The full replay makes about 100 MiB of temporary word data.

```bash
python3 -B toy.py
python3 -B replay.py
python3 -B replay.py --bench
```

The last command includes the first two tests. It measures nine methods on twelve preselected inputs from six historical batches. On each input it discards one warmup, then shuffles the method order in each of seven rounds. The time units are nanoseconds. The speed column compares against the full transform with the same target, within the same input and repetition. Timing begins with the folded word arrays and excludes generation of those arrays. Timings are machine dependent.

## Model and definitions

Each of the first two blocks uses all choices of six increasing positions e₁,…,e₆ in [0,188). Let t be the sum of 3^(6−i) 2^eᵢ over those positions. Each of the 1458 unit classes modulo 2187 has total mass 1/1458, split evenly within the class. At input u the first block multiplies the label by 2^532 and uses phase exp(2πi u 2^532 t / 3^96). It folds the resulting complex mass by the multiplied label modulo N = 729². The second block uses multiplier 2^344, denominator 3^90 and fold length 729. The recurrence in word.cpp appends a chosen position by t ↦ 3t + 2^e.

Write x for the first folded array, F for the unnormalized positive-sign DFT, z = |Fx|² and H for the analogous second-block energy. Fix v in [0,729). K(v) sums z(v+729j) over j in [0,729). To obtain V_b(v), group those terms by j modulo b, sum within each group, square, then sum. For r in {9,27}, fold KH and V_b separately by v modulo 729/r and take their dot product. The two folds use the same class and the same v residues.

## Six columns

Let M = N/9. For s in (1,4,7,2,5,8) form Y_s = F[x(9j+s)] of length M. The other columns vanish. Put g = Σ |Y_s|². The inverse transform of g gives exactly the lags divisible by nine of the circular autocorrelation of x. For each triple (A,B,C) of consecutive columns in that order form

    B conj(A) + C conj(B) + exp(−2πi h/M) A conj(C)

at frequency h. Call the sum over both triples c. The last phase accounts for a wrap from column 7 or 8 to column 1 or 2. For each v, summing over h = v+729j with 0 ≤ j < 81 gives

    K = 9 Σ g
    V₈₁ = 81 Σ g²
    V₂₄₃ = 27 Σ g² + 54 Σ |c|².

The last identity follows by summing the squares of 3[g+2 Re(exp(2πi(h/(3M)+t/3)) c)] over t = 0,1,2. The scalar g alone loses the extra information. The two unit-supported inputs δ₁+δ₄ and δ₁+δ₂ give the same g and distinct V₂₄₃.

The left fold at r=9 retains one real branch and four conjugate pairs. In the time-domain convolution a nonzero residue and its negative sum to nine, producing a carry of one. The implementation compares this explicit carry to the conjugate spectral product. Negative controls omit the carry, keep only the zero branch, take absolute values branchwise, omit the wrap phase, or discard the imaginary lag components.

## Inputs and scope

The table ref/probes.tsv retains the source batch and row, class index i, and exact integer u used for regeneration. T and D mark historical maxima of a weighted diagnostic or of a rear-block product. The auxiliary f and g columns are unused in these transforms. The file ref/norms.bin is a little-endian unsigned 64-bit array of shape (12,6,729) with archived centres scaled by 2^40. Channels are √K, fourth roots of V₉, V₂₇, V₈₁ and V₂₄₃, and √H. The replay compares the four relevant channels to these reference centres and independently compares the full and short transforms using the same regenerated vectors.

These are numerical checks on selected inputs. No timing, error observation or sampled frequency statistic is a uniform theorem. The full-batch upper bounds and the retrospective 5/9 screening experiment are outside this package.
