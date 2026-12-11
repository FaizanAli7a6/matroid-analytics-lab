<p align="center">
  <a href="https://faizanali7a6.github.io/matroid-analytics-lab/"><strong>🌐 VISIT THE LIVE INTERACTIVE WEBSITE →</strong></a>
</p>

# dual-chow-lab

An independent computational exploration of **dual Chow polynomials** for finite ranked posets and selected matroids.

This project is inspired by:

> Giovanni Caiolo, Luis Ferroni, and Elena Hoster,  
> *Dual Chow Polynomials of Matroids and Posets*, arXiv:2605.28474 (2026).  
> https://arxiv.org/abs/2605.28474

## What does this project do?

The application computes dual Chow polynomials from the chain formula in Theorem 4.1 of the paper for supported finite bounded ranked posets. It currently includes lattices of flats of uniform matroids, basic polynomial diagnostics, root plots, and a Streamlit interface.

It also displays a polynomial reported in Remark 7.4 of the paper as a reference example. The poset structure in that remark is not reconstructed in version 0.1.0; the app analyzes the published polynomial only.

## Academic attribution

This repository is an independent computational exploration inspired by the research paper *Dual Chow Polynomials of Matroids and Posets* by Giovanni Caiolo, Luis Ferroni, and Elena Hoster. The mathematical results and conjectures discussed are attributed to the original authors. The code, experiments, and visualizations in this repository are an independent implementation unless otherwise stated.

This project does not claim authorship of the paper's mathematics, prove any open conjecture, or reproduce the authors' research in full.

## Features in version 0.1.0

- Finite bounded ranked poset representation.
- Möbius function computation by its defining recurrence.
- Dual Chow polynomial computation using Theorem 4.1.
- Lattice-of-flats construction for uniform matroids `U(r,n)`.
- Coefficient symmetry and unimodality checks.
- Numerical complex-root analysis with an explicit tolerance.
- Hasse diagram and coefficient/root visualizations.
- A reference analysis of the polynomial in Remark 7.4.

## Mathematical scope and limitations

The implementation is intentionally limited. It is not a general-purpose matroid package and does not implement every construction in the paper.

- Uniform matroids are represented by their known lattices of flats.
- General finite ranked posets can be supplied to the core `FinitePoset` class.
- The chain formula is computationally expensive as the number of elements and chains grows. The app limits the size of uniform matroids for responsiveness.
- Root classification is numerical, not a proof of real-rootedness.
- The deletion formula from Theorem 6.6 is documented but is not yet implemented as a general matroid operation.
- The EL-shellable poset pictured in Remark 7.4 is not yet reconstructed; only its published polynomial is analyzed.
- No claim is made that finite experiments prove Conjecture 7.3.

## Installation (Windows PowerShell)

Install Python 3.10 or newer. Open PowerShell in this repository folder and run:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[dev]"
```

If PowerShell blocks virtual-environment activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Run the application

```powershell
streamlit run app.py
```

Streamlit will print a local URL, usually `http://localhost:8501`, which you can open in your browser.

## Run tests

```powershell
python -m pytest
```

## Quick Python example

```python
from dual_chow_lab.examples import uniform_matroid
from dual_chow_lab.dual_chow import dual_chow_polynomial

poset = uniform_matroid(rank=2, n=3)
polynomial = dual_chow_polynomial(poset)
print(polynomial)
```

The expected result is `2*x + 2`, matching Proposition 6.9 for `U(2,3)`.

## Key mathematical references in the paper

- Theorem 4.1: chain formula for the dual Chow polynomial of a weakly ranked bounded poset.
- Theorem 4.3: nonnegativity and unimodality under the stated Möbius-sign condition.
- Theorem 4.9: gamma-expansion in terms of the flag h-vector.
- Proposition 6.8: for the Boolean matroid `U(r,r)`, the dual Chow polynomial equals the Eulerian polynomial.
- Proposition 6.9: explicit formula for uniform matroids.
- Theorem 6.6: deletion formula, under its stated hypotheses.
- Conjecture 7.3: real-rootedness conjecture for dual Chow polynomials of matroids.
- Remark 7.4: an EL-shellable poset whose dual Chow polynomial is not real-rooted.

## License

The source code in this repository is offered under the MIT License. The research paper is a separate work and remains subject to its own terms. The paper PDF is not redistributed here.
