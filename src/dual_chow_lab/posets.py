"""Finite bounded ranked posets used by the dual Chow chain formula."""

from dataclasses import dataclass
from typing import Callable, Hashable, Iterable


@dataclass
class FinitePoset:
    """A finite poset with a specified weak rank function.

    `leq(a, b)` must describe the partial order, and `rank` must be
    additive on comparable intervals. Elements must be hashable.
    """

    elements: tuple[Hashable, ...]
    rank: dict[Hashable, int]
    leq: Callable[[Hashable, Hashable], bool]
    bottom: Hashable
    top: Hashable
    name: str = "finite ranked poset"

    def __post_init__(self):
        if len(set(self.elements)) != len(self.elements):
            raise ValueError("Poset elements must be unique.")
        element_set = set(self.elements)
        if self.bottom not in element_set or self.top not in element_set:
            raise ValueError("bottom and top must be elements of the poset.")
        if set(self.rank) != element_set:
            raise ValueError("A rank value must be supplied for every element.")
        if not self.leq(self.bottom, self.top):
            raise ValueError("The bottom element must be below the top element.")
        for a in self.elements:
            if not self.leq(a, a):
                raise ValueError("The order relation must be reflexive.")
            if not self.leq(self.bottom, a) or not self.leq(a, self.top):
                raise ValueError("Every element must lie between bottom and top.")
            if self.rank[a] < 0:
                raise ValueError("Ranks must be nonnegative.")
        if self.rank[self.bottom] != 0:
            raise ValueError("The bottom element must have rank zero.")
        if self.rank[self.top] <= 0:
            raise ValueError("The top element must have positive rank.")
        for a in self.elements:
            for b in self.elements:
                if self.leq(a, b):
                    if self.rank[a] > self.rank[b]:
                        raise ValueError("Rank must be nondecreasing along the order.")
                    # A strict comparable pair must have strictly increasing rank
                    # for a weak rank function.
                    if a != b and self.rank[a] == self.rank[b]:
                        raise ValueError("Strict comparable elements need increasing rank.")

    @property
    def total_rank(self) -> int:
        return self.rank[self.top]

    def lt(self, a: Hashable, b: Hashable) -> bool:
        return a != b and self.leq(a, b)

    def interval(self, a: Hashable, b: Hashable) -> tuple[Hashable, ...]:
        if not self.leq(a, b):
            raise ValueError("The interval endpoints are not comparable.")
        return tuple(x for x in self.elements if self.leq(a, x) and self.leq(x, b))

    def rank_difference(self, a: Hashable, b: Hashable) -> int:
        if not self.leq(a, b):
            raise ValueError("The interval endpoints are not comparable.")
        return self.rank[b] - self.rank[a]

    def validate_transitivity(self) -> None:
        for a in self.elements:
            for b in self.elements:
                for c in self.elements:
                    if self.leq(a, b) and self.leq(b, c) and not self.leq(a, c):
                        raise ValueError("The supplied order relation is not transitive.")
