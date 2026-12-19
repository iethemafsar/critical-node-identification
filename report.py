def show_network(network, limit=5):   
    
    shown_count = 0
    for node, neighbors in network.items():
        if shown_count == limit:
            break
        if len(neighbors) == 0:
            print(f"{node} -> none")
        else:
            for neighbor in neighbors:
                print(f"{node} -> {neighbor}")
        shown_count += 1   
        


def show_network_load_summary(network):
    node_count = len(network)
    edge_count = 0

    for neighbors in network.values():
        edge_count += len(neighbors)
    print(f"Loaded: {node_count} nodes, {edge_count} edges")
