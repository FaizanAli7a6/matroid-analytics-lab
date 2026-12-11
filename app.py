import streamlit as st
import sympy as sp

from dual_chow_lab.examples import (
    boolean_lattice, uniform_matroid, remark_7_4_polynomial
)
from dual_chow_lab.dual_chow import dual_chow_polynomial
from dual_chow_lab.analysis import (
    coefficients_low_to_high, is_palindromic, is_unimodal, numerical_roots
)
from dual_chow_lab.visualizations import (
    plot_coefficients, plot_roots, plot_hasse_diagram
)

st.set_page_config(page_title="Dual Chow Lab", page_icon="∑", layout="wide")
st.title("Dual Chow Lab")
st.caption("An independent computational exploration inspired by Caiolo, Ferroni & Hoster (2026).")

st.info(
    "This tool performs computations for selected examples. Numerical root checks "
    "are experiments, not proofs of real-rootedness and not proofs of Conjecture 7.3."
)

mode = st.sidebar.selectbox(
    "Choose an experiment",
    ["Uniform matroid", "Boolean lattice", "Published Remark 7.4 polynomial"]
)

poset = None
if mode == "Uniform matroid":
    rank = st.sidebar.slider("Rank r", min_value=1, max_value=5, value=2)
    n = st.sidebar.slider("Ground-set size n", min_value=rank, max_value=7, value=max(rank, 3))
    poset = uniform_matroid(rank, n)
    polynomial = dual_chow_polynomial(poset)
    st.subheader(f"Uniform matroid U({rank},{n})")
    st.write("Its flats are all subsets of size smaller than the rank, together with the full ground set.")
elif mode == "Boolean lattice":
    rank = st.sidebar.slider("Rank", min_value=1, max_value=5, value=3)
    poset = boolean_lattice(rank)
    polynomial = dual_chow_polynomial(poset)
    st.subheader(f"Boolean lattice B({rank})")
    st.write("This is the lattice of all subsets of a set with the selected number of elements.")
else:
    polynomial = remark_7_4_polynomial()
    st.subheader("Polynomial reported in Remark 7.4")
    st.write(
        "The paper reports this polynomial for an EL-shellable poset. "
        "Version 0.1.0 analyzes the published polynomial; it does not yet encode "
        "or reconstruct the poset shown in the paper."
    )

x = sp.Symbol("x")
st.latex(sp.latex(polynomial))
st.write(f"**Degree:** {sp.Poly(polynomial, x).degree()}")
st.write(f"**Coefficients (constant term first):** {coefficients_low_to_high(polynomial)}")
st.write(f"**Palindromic:** {is_palindromic(polynomial)}")
st.write(f"**Unimodal:** {is_unimodal(polynomial)}")

root_data = numerical_roots(polynomial)
st.write(f"**Numerically real-rooted:** {root_data['numerically_real_rooted']}")
st.write(f"**Numerically all roots nonpositive real:** {root_data['numerically_nonpositive_real_roots']}")
st.caption(f"Numerical imaginary-part tolerance: {root_data['tolerance']}. This is not a proof.")

left, right = st.columns(2)
with left:
    st.pyplot(plot_coefficients(polynomial), clear_figure=True)
with right:
    st.pyplot(plot_roots(polynomial), clear_figure=True)

with st.expander("Computed roots"):
    for root in root_data["roots"]:
        st.code(f"{root.real:.10f} {root.imag:+.10f}i")

if poset is not None:
    st.subheader("Poset structure")
    st.write(f"Number of elements in the lattice: {len(poset.elements)}")
    if len(poset.elements) <= 100:
        st.pyplot(plot_hasse_diagram(poset), clear_figure=True)
    else:
        st.warning("Hasse diagram hidden because this example is too large for a readable plot.")

with st.expander("Research context"):
    st.markdown("""
    - **Theorem 4.1:** gives the chain formula used for supported finite ranked posets.
    - **Proposition 6.8:** for the Boolean matroid, the dual Chow polynomial equals the Eulerian polynomial.
    - **Proposition 6.9:** gives an explicit formula for uniform matroids.
    - **Conjecture 7.3:** asks whether every matroid's dual Chow polynomial has only nonpositive real zeros.
    - **Remark 7.4:** gives an EL-shellable poset with a dual Chow polynomial that is not real-rooted.

    Source: [Caiolo, Ferroni & Hoster, arXiv:2605.28474](https://arxiv.org/abs/2605.28474).
    """)
