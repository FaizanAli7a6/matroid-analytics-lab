"""Möbius function for finite posets."""

from functools import lru_cache


def mobius_function(poset):
    """Return a memoized function mu(a,b) for comparable pairs.

    Uses the defining recurrence:
      mu(a,a) = 1
      mu(a,b) = -sum(mu(a,z) for a <= z < b), when a < b.
    """
    @lru_cache(maxsize=None)
    def mu(a, b):
        if not poset.leq(a, b):
            raise ValueError("Möbius function is only defined here for comparable pairs.")
        if a == b:
            return 1
        lower_interval = [
            z for z in poset.interval(a, b)
            if z != b
        ]
        return -sum(mu(a, z) for z in lower_interval)

    return mu
