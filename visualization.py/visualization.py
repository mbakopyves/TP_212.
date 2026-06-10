"""
visualization.py — Équipe B : Visualisation
Projet : Chiffrement des données bancaires (planification / graph coloring)

Rôle :
- Convertir le graphe de l'équipe A en NetworkX
- Afficher le graphe
- Exporter en image PNG
"""

import networkx as nx
import matplotlib.pyplot as plt


# ─────────────────────────────────────────────
# CONVERSION Graph (Équipe A) → NetworkX
# ─────────────────────────────────────────────

def convert_to_networkx(custom_graph):
    """
    Convertit la classe Graph de l'équipe A en NetworkX Graph.
    """
    G = nx.Graph()

    # Ajouter les sommets
    for node in custom_graph.get_vertices():
        G.add_node(node)

    # Ajouter les arêtes (éviter doublons)
    for node in custom_graph.get_vertices():
        for neighbor in custom_graph.get_neighbors(node):
            if not G.has_edge(node, neighbor):
                G.add_edge(node, neighbor)

    return G


# ─────────────────────────────────────────────
# AFFICHAGE PRINCIPAL
# ─────────────────────────────────────────────

def draw_graph(
    graph,
    title="Graphe de conflits — Transactions Bancaires",
    output_path="graph_chiffrement.png",
    layout="spring"
):
    """
    Affiche et sauvegarde un graphe en PNG.

    Paramètres :
        graph       : Graph équipe A OU NetworkX
        title       : titre du graphe
        output_path : fichier PNG de sortie
        layout      : spring, circular, kamada_kawai, shell
    """

    # Si graphe équipe A → conversion obligatoire
    if not isinstance(graph, nx.Graph):
        graph = convert_to_networkx(graph)

    fig, ax = plt.subplots(figsize=(12, 8))

    # ── Layouts ─────────────────────────────
    layouts = {
        "spring": nx.spring_layout(graph, seed=42),
        "circular": nx.circular_layout(graph),
        "kamada_kawai": nx.kamada_kawai_layout(graph),
        "shell": nx.shell_layout(graph),
    }

    pos = layouts.get(layout, nx.spring_layout(graph, seed=42))

    # ── Arêtes ──────────────────────────────
    nx.draw_networkx_edges(
        graph,
        pos,
        edge_color="black",
        width=1.5,
        ax=ax
    )

    # ── Nœuds ───────────────────────────────
    nx.draw_networkx_nodes(
        graph,
        pos,
        node_color="white",
        node_size=750,
        edgecolors="black",
        linewidths=1.5,
        ax=ax
    )

    # ── Labels ───────────────────────────────
    nx.draw_networkx_labels(
        graph,
        pos,
        font_size=9,
        font_weight="bold",
        ax=ax
    )

    # ── Titre ────────────────────────────────
    ax.set_title(title, fontsize=13, fontweight="bold")
    ax.axis("off")

    # ── Sauvegarde ───────────────────────────
    plt.savefig(output_path, dpi=150, bbox_inches="tight")
    plt.close()

    print(f"[✔] Graphe sauvegardé : {output_path}")


# ─────────────────────────────────────────────
# AFFICHAGE INFOS (optionnel mais utile)
# ─────────────────────────────────────────────

def display_graph_info(graph):
    """
    Affiche les informations du graphe (compatible équipe A).
    """

    if isinstance(graph, nx.Graph):
        G = graph
    else:
        G = convert_to_networkx(graph)

    print("\n" + "=" * 50)
    print(" RAPPORT GRAPHE - TRANSACTIONS BANCAIRES")
    print("=" * 50)
    print(f" Nœuds (transactions) : {G.number_of_nodes()}")
    print(f" Arêtes (conflits)    : {G.number_of_edges()}")

    degrees = dict(G.degree())
    if degrees:
        max_node = max(degrees, key=degrees.get)
        print(f" Degré max            : {degrees[max_node]} ({max_node})")

    print("=" * 50)


# ─────────────────────────────────────────────
# TEST LOCAL
# ─────────────────────────────────────────────

if __name__ == "__main__":
    import networkx as nx

    G = nx.Graph()
    G.add_edges_from([
        ("A", "B"),
        ("A", "C"),
        ("B", "D"),
        ("C", "D")
    ])

    display_graph_info(G)
    draw_graph(G)