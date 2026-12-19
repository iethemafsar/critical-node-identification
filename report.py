def show_network(network):   

    for node, neighbors in network.items():
        if len(neighbors) == 0:
            print(f"{node} -> none")
        else:
            for neighbor in neighbors:
                print(f"{node} -> {neighbor}")