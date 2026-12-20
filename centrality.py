import networkx as nx

def build_graph(network):
    graph = nx.DiGraph()

    for node in network:
        graph.add_node(node)
    for node in network:
        for neighbor in network[node]:
            graph.add_edge(node, neighbor )
    return graph
