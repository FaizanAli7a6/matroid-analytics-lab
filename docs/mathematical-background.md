# Mathematical background (beginner edition)

## 1. Poset

A partially ordered set, or **poset**, is a collection of objects with a relation that tells us when one object is below another. For subsets, inclusion is a familiar example: `{1}` is below `{1,2}` because it is contained in it.

## 2. Bounded ranked poset

A bounded poset has a smallest element (bottom) and a largest element (top). A rank function assigns levels to elements and measures the rank difference between comparable elements.

## 3. Möbius function

The Möbius function is an integer-valued function on comparable pairs. It is defined recursively:
- `mu(a,a) = 1`
- `mu(a,b) = -sum(mu(a,z))` over `a <= z < b`, when `a < b`.

It is a poset analogue of an inclusion-exclusion bookkeeping device.

## 4. Dual Chow polynomial

The research paper defines a dual Chow function using a sign-twisted reverse of a kernel in an incidence algebra. For the characteristic function, the resulting invariant is the dual Chow polynomial.

The implementation in this repository uses the chain formula from Theorem 4.1. For a bounded weakly ranked poset of rank `r`, it sums over all strict chains from a starting element to the top, weighted by Möbius values and rank-dependent polynomial factors.

For an interval of rank difference `d`, the factor `(x^d - x)/(x - 1)` is exactly `x + x^2 + ... + x^(d-1)`. If `d=1`, this is the zero polynomial.

## 5. Matroids and uniform matroids

A matroid abstracts the idea of independence. A uniform matroid `U(r,n)` is the simplest family: every subset of at most `r` elements is independent.

Its lattice of flats consists of all subsets of size less than `r`, together with the whole ground set as the top flat. This gives a useful family of examples to compute.

## 6. Real-rootedness

A polynomial is real-rooted if all its complex roots are actually real numbers. The paper's Conjecture 7.3 asks whether every matroid's dual Chow polynomial has only nonpositive real roots.

A computer can approximate roots and test whether their imaginary parts are small. This is useful evidence for an example, but it is not a proof of a theorem or conjecture.
