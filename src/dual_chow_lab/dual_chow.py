"""Dual Chow polynomial computation using Theorem 4.1."""

import sympy as sp
from .mobius import mobius_function

x = sp.Symbol("x")


def _chains_from_to(poset, start, end):
    """Generate all strict chains start = c0 < ... < cm = end."""
    if start == end:
        yield (start,)
        return

    candidates = [
        element for element in poset.interval(start, end)
        if element not in (start, end)
    ]

    def extend(current, chain):
        if current == end:
            yield tuple(chain)
            return
        next_elements = [
            z for z in candidates
            if poset.lt(current, z) and poset.leq(z, end)
        ]
        # The endpoint is always a possible next step.
        next_elements.append(end)
        for nxt in next_elements:
            if nxt == current:
                continue
            yield from extend(nxt, chain + [nxt])

    yield from extend(start, [start])


def dual_chow_polynomial(poset):
    """Compute H*_P(x) from Theorem 4.1.

    Formula:
      (-1)^r sum_{bottom <= c0 < ... < cm = top}
        mu(bottom,c0) * product_i[
          mu(c_{i-1},c_i) * (x^d - x)/(x-1)
        ],
    where d is the rank difference of the interval.

    The factor (x^d-x)/(x-1) is interpreted exactly as
    x + x^2 + ... + x^(d-1), and is zero when d=1.
    """
    mu = mobius_function(poset)
    total = sp.Integer(0)
    for start in poset.elements:
        if not poset.leq(poset.bottom, start):
            continue
        for chain in _chains_from_to(poset, start, poset.top):
            term = sp.Integer(mu(poset.bottom, start))
            for left, right in zip(chain, chain[1:]):
                d = poset.rank_difference(left, right)
                interval_factor = sum((x ** k for k in range(1, d)), sp.Integer(0))
                term *= mu(left, right) * interval_factor
            total += term
    return sp.expand((-1) ** poset.total_rank * total)
