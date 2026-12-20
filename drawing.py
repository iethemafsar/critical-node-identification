import matplotlib.pyplot as plt
import networkx as nx
from centrality import build_graph


def draw_network(network, values=None, source=None):
    graph = build_graph(network)
    positions = nx.kamada_kawai_layout(graph)

    colors = []
    for node in graph.nodes():
        if values is None:
            colors.append(0)
        else:
            colors.append(values.get(node, 0))

    small = len(graph) <= 30
    size = 300 if small else 40

    drawn = nx.draw_networkx_nodes(graph, positions, node_color=colors, cmap="Reds",
                                   vmin=0, vmax=1, node_size=size, edgecolors="gray")
    nx.draw_networkx_edges(graph, positions, node_size=size)
    if small:
        nx.draw_networkx_labels(graph, positions)

    if values is not None:
        plt.colorbar(drawn, label="NRP")
    if source is not None:
        nx.draw_networkx_nodes(graph, positions, nodelist=[source], node_color="none",
                               edgecolors="blue", linewidths=3, node_size=size * 2)

    plt.axis("off")
    plt.show()