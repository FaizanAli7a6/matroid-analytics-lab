
"""Plotting helpers for the Dual Chow Lab."""

import matplotlib.pyplot as plt
import networkx as nx
import sympy as sp


def plot_coefficients(poly):
    """Plot the coefficients of a polynomial."""
    x = sp.Symbol("x")
    p = sp.Poly(poly, x)

    coeffs = list(reversed([float(c) for c in p.all_coeffs()]))

    fig, ax = plt.subplots()
    ax.bar(range(len(coeffs)), coeffs)

    ax.set_xlabel("Power of x")
    ax.set_ylabel("Coefficient")
    ax.set_title("Dual Chow polynomial coefficients")
    ax.set_xticks(range(len(coeffs)))

    fig.tight_layout()
    return fig


def plot_roots(poly, tolerance=1e-8):
    """Plot numerically computed polynomial roots."""
    from .analysis import numerical_roots

    data = numerical_roots(poly, tolerance=tolerance)
    roots = data["roots"]

    fig, ax = plt.subplots()
    ax.scatter(
        [z.real for z in roots],
        [z.imag for z in roots]
    )

    ax.axhline(0, linewidth=0.8)
    ax.axvline(0, linewidth=0.8)

    ax.set_xlabel("Real part")
    ax.set_ylabel("Imaginary part")
    ax.set_title("Numerically computed roots")
    ax.grid(True, alpha=0.25)

    fig.tight_layout()
    return fig


def plot_hasse_diagram(poset):
    """Draw the Hasse diagram of a finite poset."""
    graph = nx.DiGraph()

    graph.add_nodes_from(poset.elements)

    # Add only cover relations.
    for a in poset.elements:
        for b in poset.elements:
            if poset.lt(a, b):

                has_middle = any(
                    poset.lt(a, z) and poset.lt(z, b)
                    for z in poset.elements
                    if z not in (a, b)
                )

                if not has_middle:
                    graph.add_edge(a, b)

    # Assign rank layers to nodes.
    # NetworkX expects an attribute name for subset_key,
    # not a lambda function.
    for node in graph.nodes:
        graph.nodes[node]["layer"] = poset.rank[node]

    positions = nx.multipartite_layout(
        graph,
        subset_key="layer",
        align="vertical"
    )

    # Create readable node labels.
    labels = {}

    for node in graph.nodes:
        if isinstance(node, frozenset):
            labels[node] = (
                "∅"
                if not node
                else "{" + ",".join(map(str, sorted(node))) + "}"
            )
        else:
            labels[node] = "TOP"

    fig, ax = plt.subplots(figsize=(9, 6))

    nx.draw_networkx(
        graph,
        positions,
        labels=labels,
        node_size=900,
        font_size=7,
        arrows=False,
        ax=ax
    )

    ax.set_title(f"Hasse diagram: {poset.name}")
    ax.axis("off")

    fig.tight_layout()
    return fig
