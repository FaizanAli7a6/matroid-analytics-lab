import sympy as sp
from dual_chow_lab.examples import boolean_lattice, uniform_matroid, remark_7_4_polynomial
from dual_chow_lab.dual_chow import dual_chow_polynomial
from dual_chow_lab.analysis import is_palindromic, is_unimodal, numerical_roots

x = sp.Symbol("x")


def test_boolean_rank_two_matches_eulerian_polynomial():
    assert sp.expand(dual_chow_polynomial(boolean_lattice(2)) - (x + 1)) == 0


def test_boolean_rank_three_matches_eulerian_polynomial():
    assert sp.expand(dual_chow_polynomial(boolean_lattice(3)) - (x**2 + 4*x + 1)) == 0


def test_uniform_u23_matches_proposition_6_9():
    assert sp.expand(dual_chow_polynomial(uniform_matroid(2, 3)) - (2*x + 2)) == 0


def test_uniform_u33_is_boolean_case():
    assert sp.expand(dual_chow_polynomial(uniform_matroid(3, 3)) - (x**2 + 4*x + 1)) == 0


def test_published_remark_7_4_polynomial_is_palindromic():
    assert is_palindromic(remark_7_4_polynomial())


def test_published_remark_7_4_polynomial_is_unimodal():
    assert is_unimodal(remark_7_4_polynomial())


def test_published_remark_7_4_polynomial_is_not_numerically_real_rooted():
    assert not numerical_roots(remark_7_4_polynomial())["numerically_real_rooted"]
