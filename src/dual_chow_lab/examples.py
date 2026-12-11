"""Supported example posets and uniform matroid lattices of flats."""

from itertools import combinations
from .posets import FinitePoset


TOP = ("__TOP__",)


def boolean_lattice(rank: int) -> FinitePoset:
    """Lattice of all subsets of a rank-element set."""
    if rank < 1:
        raise ValueError("rank must be at least 1")
    ground = tuple(range(rank))
    subsets = [
        frozenset(c)
        for size in range(rank + 1)
        for c in combinations(ground, size)
    ]
    ranks = {subset: len(subset) for subset in subsets}

    def leq(a, b):
        return a.issubset(b)

    return FinitePoset(
        elements=tuple(subsets),
        rank=ranks,
        leq=leq,
        bottom=frozenset(),
        top=frozenset(ground),
        name=f"Boolean lattice B_{rank}",
    )


def uniform_matroid(rank: int, n: int) -> FinitePoset:
    """Return the lattice of flats of the uniform matroid U(rank,n).

    For U(r,n), proper flats are subsets of size < r; the ground set
    itself is the top flat. This implementation supports 1 <= r <= n.
    """
    if not (1 <= rank <= n):
        raise ValueError("Require 1 <= rank <= n.")
    ground = tuple(range(n))
    proper_flats = [
        frozenset(c)
        for size in range(rank)
        for c in combinations(ground, size)
    ]
    elements = tuple(proper_flats) + (TOP,)
    ranks = {flat: len(flat) for flat in proper_flats}
    ranks[TOP] = rank

    def leq(a, b):
        if b == TOP:
            return True
        if a == TOP:
            return b == TOP
        return a.issubset(b)

    return FinitePoset(
        elements=elements,
        rank=ranks,
        leq=leq,
        bottom=frozenset(),
        top=TOP,
        name=f"Uniform matroid U({rank},{n}) flat lattice",
    )


def remark_7_4_polynomial():
    """Published polynomial from Remark 7.4 (poset structure not encoded)."""
    import sympy as sp
    x = sp.Symbol("x")
    return 4*x**5 + 39*x**4 + 120*x**3 + 120*x**2 + 39*x + 4
