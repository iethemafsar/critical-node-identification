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



def show_metrics(metrics):
    names = list(metrics)           
    nodes = metrics[names[0]]        

    header = f"{'Node':<8}"
    for name in names:
        header += f"{name:>10}"
    print(header)
    print("-" * len(header))

    for node in nodes:
        row = f"{node:<8}"
        for name in names:
            row += f"{metrics[name][node]:>10.3f}"
        print(row)



def show_correlations(results, best):
    print()
    print(f"{'Metric':<10}{'r':>8}")
    print("-" * 18)

    for name in sorted(results, key=results.get, reverse=True):
        print(f"{name:<10}{results[name]:>8.3f}")

    print()
    print(f"Best predictor (en iyi tahmin eden metrik): {best}")


