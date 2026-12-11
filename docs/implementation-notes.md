# Implementation notes

## Core formula

Theorem 4.1 is implemented in `src/dual_chow_lab/dual_chow.py`.

For a bounded weakly ranked poset `(P,rho)` of total rank `r`, the implementation sums over all strict chains:

`bottom <= c0 < c1 < ... < cm = top`

Each chain contributes:

`(-1)^r * mu(bottom,c0) * product_i(mu(c[i-1],c[i]) * (x^d - x)/(x - 1))`

where `d = rank(c[i]) - rank(c[i-1])`.

The quotient is evaluated as the exact polynomial `x + x^2 + ... + x^(d-1)`. It is zero when `d=1`.

## Möbius values

The Möbius function is computed recursively from its defining recurrence. Results are memoized during a calculation.

## Numerical roots

SymPy computes numerical approximations. The real-rootedness label checks whether every root has imaginary part at most `1e-8`. This tolerance is configurable in the Python API. It is an experimental diagnostic only.
