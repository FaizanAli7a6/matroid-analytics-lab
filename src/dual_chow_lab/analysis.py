"""Coefficient and numerical root diagnostics."""

import sympy as sp


def coefficients_low_to_high(poly):
    poly = sp.Poly(sp.expand(poly), sp.Symbol("x"))
    return [int(c) for c in reversed(poly.all_coeffs())]


def is_palindromic(poly):
    coeffs = coefficients_low_to_high(poly)
    return coeffs == coeffs[::-1]


def is_unimodal(poly):
    coeffs = coefficients_low_to_high(poly)
    if any(c < 0 for c in coeffs):
        return False
    # A sequence is unimodal if it never decreases and then increases.
    peak = max(range(len(coeffs)), key=lambda i: coeffs[i])
    return all(coeffs[i] <= coeffs[i + 1] for i in range(peak)) and all(
        coeffs[i] >= coeffs[i + 1] for i in range(peak, len(coeffs) - 1)
    )


def numerical_roots(poly, tolerance=1e-8):
    """Return numerical roots and a tolerance-based real-rootedness flag.

    This is a numerical diagnostic, not a mathematical proof.
    """
    x = sp.Symbol("x")
    roots = [complex(root) for root in sp.nroots(sp.Poly(poly, x), maxsteps=200)]
    all_real = all(abs(root.imag) <= tolerance for root in roots)
    nonpositive = all(root.real <= tolerance for root in roots) if all_real else False
    return {
        "roots": roots,
        "numerically_real_rooted": all_real,
        "numerically_nonpositive_real_roots": all_real and nonpositive,
        "tolerance": tolerance,
    }
