# Finite moment checks

These four independent Lean modules import only Init. The central inequality, Global61.polynomialAll, holds for every finite list of natural numbers. For power sums A, V and C of orders 1, 2 and 3 it states

    4900 V³ ≤ (29 A V + 41 C)².

The proof splits at 2V = A². Algebra69 and Algebra70 check signed centering identities and the quotient carry. Algebra71 checks the corresponding lag decomposition, the three-channel energy polynomial and a pairwise minor identity. The list inequality can be applied to nonnegative rational inputs by clearing denominators. This last observation is outside the Lean statement.

Run `python3 -B check.py` for the integer controls or `python3 -B check.py --lean` with the pinned Lean 4.35.0-rc2 toolchain to compile all four files. The checks need only the Python standard library. The Gaussian integer tests use small exactly representable components. They cover the cyclic wrap and the two three-component blocks of the six-column construction.

No estimates for unsampled Collatz inputs or for the total density follow from these tests alone.
