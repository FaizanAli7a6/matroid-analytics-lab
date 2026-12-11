# Research paper notes

**Source:** Giovanni Caiolo, Luis Ferroni, and Elena Hoster, *Dual Chow Polynomials of Matroids and Posets*, arXiv:2605.28474 (2026).

These notes summarize selected results relevant to version 0.1.0. They are not a substitute for the paper.

| Result | Location | Meaning | Project status |
|---|---|---|---|
| Chain formula | Theorem 4.1 | Computes the dual Chow polynomial from chains and Möbius values in a bounded weakly ranked poset. | Implemented for finite posets with a supplied rank function. |
| Unimodality criterion | Theorem 4.3 | Gives nonnegative and unimodal coefficients under a stated Möbius-sign condition. | Basic coefficient diagnostic implemented; theorem hypotheses are not automatically certified. |
| Gamma expansion | Theorem 4.9 | Expresses the polynomial in a gamma basis using the flag h-vector. | Not implemented in v0.1.0. |
| Boolean matroid case | Proposition 6.8 | The dual Chow polynomial of `U(r,r)` equals the Eulerian polynomial. | Tested for small ranks. |
| Uniform matroids | Proposition 6.9 | Gives an explicit formula for `U(r,n)`. | The lattice-of-flats chain formula is implemented; separate closed-form cross-checks can be added. |
| Deletion formula | Theorem 6.6 | Gives a deletion decomposition under the theorem's hypotheses. | Documented, not yet implemented. |
| Real-rootedness conjecture | Conjecture 7.3 | Conjectures nonpositive real zeros for dual Chow polynomials of matroids. | Numerical exploration only; no proof claimed. |
| Shellable poset example | Remark 7.4 | Gives an EL-shellable poset whose dual Chow polynomial is not real-rooted. | Published polynomial analyzed; poset structure not reconstructed. |

## Important mathematical caution

The paper proves real-rootedness for dual Chow polynomials of uniform matroids, but Conjecture 7.3 concerns all matroids. The existence of a non-real-rooted example among EL-shellable posets does not contradict that matroid conjecture: the poset class in that example is broader than matroid geometric lattices.
