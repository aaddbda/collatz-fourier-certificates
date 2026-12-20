# Normalization and inference

Write N = 729 and S = 2^40. Use an unnormalized forward DFT with negative sign. Subscripting k or v in a cyclic sum always means reduction modulo the length. Each row in input/groups.tsv fixes x and its decomposition into a panel representative plus a multiple of 3^69. Its base points have the form x + v 3^84 for 0 ≤ v < N. The sample threshold is d > 16384, and δ is the upper endpoint of the bin containing d.

## Energy and lag selection

Let z be the first block transform divided by 1458, and f the second block magnitude at the same base point. The first input vanishes at multiples of three. Hence the three transform entries spaced by 243 sum to zero. The sum of the fourth powers of their magnitudes is at most half the square of their total energy by the triangle area identity. Merging energy classes preserves this upper bound.

For mod-81 class energies E, set B = Σ Eᵣ² / 2. The Fourier magnitudes of E are |C₉ₖ|/2916 where C is the first input's cyclic autocorrelation. The even sequence Aₖ = Σ f⁴ |C₉ₖ|² is the DFT of a nonnegative weighted autocorrelation R. A cosine polynomial P with P(0)=1 and P≥0 on all 81 residues gives R₀ ≤ Σ P(s) Rₛ. This is the certificate tested in Global43. For 13 consecutive lags the Fejér numerator uses weights 14 at zero and 2(14−k) at k=1,…,13, divided by 196.

## Shared recursion

Use M=N². After the first block is grouped by the refined label modulo M, retain the original counts modulo 2187 as divisors. A change in v multiplies each label j by exp(2πi v 2^532 j/M). Relabel the second input by 2^(-188) modulo N to align its phase. In the first autocorrelation at lag l+Nm add the entire shift before reducing modulo M, including the carry when the low digit wraps. Parseval then expresses the joint sum as the squared norm of a cyclic convolution. See Global44/conv.cpp and Global44/coefficients.py.

## Overlapping signed sums

In class i take a(v) to be the fourth power of the upper integer second magnitude and h(v) the weighted first autocorrelation numerator. Write Aᵢ = Σ a, Bᵢ = Σ h, Zᵢ = Σ ah. Put Wᵢ = (2·3^(j−28) − 1458·1{j=96})(δ·2^80)^4. Choose Cᵢ = Aᵢ or the largest A in that bin. In each of the 728 real coordinates of the positive half spectrum, clip the scaled first transform of a to [−SCᵢ,SCᵢ]. For each ternary layer take m = sign(r) when 3|r| > SCᵢ and zero otherwise. Replace r by 3r−2SCᵢ m. The residual remains in that interval.

For scaled positive-half coordinates Y of the transform of h, define pₗ = Σ Wᵢ Cᵢ (mᵢₗ · Yᵢ), Q = Σ Wᵢ Aᵢ Bᵢ, D = Σ Wᵢ Cᵢ Bᵢ. For b layers,

    |N Σ Wᵢ Zᵢ − Q − (4/S) Σₗ₌₁…ᵇ pₗ/3ˡ| ≤ 1030 D (3⁻ᵇ + 6/S).

The factor four combines conjugate folding and digit weight. The complex residual uses √2 per coordinate pair and 728√2 < 1030. The last term allows for the two phase errors. Global45/certify.py uses the aggregate inputs without reading Z. For the second-moment variant use Vᵢ = N Σ h² − Bᵢ² and replace 1030 D in the ternary term by 2 Σ Wᵢ Cᵢ √(364 Vᵢ). Rounding and conversion to weighted units are in Global45/settle.py and scale.py. The procedures compress statistics. They do not establish a speedup for generating them.
