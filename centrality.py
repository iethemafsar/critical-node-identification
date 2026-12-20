import networkx as nx

def build_graph(network):
    graph = nx.DiGraph()

    for node in network:
        graph.add_node(node)
    for node in network:
        for neighbor in network[node]:
            graph.add_edge(node, neighbor )
    return graph


def undirected_metrics(graph):

    undirected_graph = nx.to_undirected(graph) 

    dc = nx.degree_centrality(undirected_graph)
    bc = nx.betweenness_centrality(undirected_graph)
    cc = nx.closeness_centrality(undirected_graph)

    metrics = {
        "dc": dc,
        "bc": bc,
        "cc": cc
    }

    return metrics



def directed_metrics(graph):
    in_dc = nx.in_degree_centrality(graph)
    out_dc = nx.out_degree_centrality(graph)
    bc = nx.betweenness_centrality(graph)
    # In-CC  = ters grafta CC → düğümün aşağıdakilere ulaşma hızı
    in_cc = nx.closeness_centrality(graph.reverse())
    # Out-CC = orijinal grafta CC → yukarıdakilerin düğüme ulaşma hızı
    out_cc = nx.closeness_centrality(graph) 

    metrics = {
        "in_dc": in_dc,
        "out_dc": out_dc,
        "bc": bc,
        "in_cc": in_cc,
        "out_cc": out_cc
    }
    
    return metrics



if __name__ == "__main__":
    from loader import load_network

    network = load_network("data/deneme_agac.csv")
    graph = build_graph(network)
    metrics = directed_metrics(graph)

    print(metrics)