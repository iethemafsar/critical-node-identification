network = {"S" : {"a"} , "a" : {"b","c"} , "b" : set() , "c" : {"d"}, "d": set() }

def show_network(network):   

 for node, neighbors in network.items():
    if len(neighbors) == 0:
        print(f"{node} -> none")
    else:
        for neighbor in neighbors:
            print(f"{node} -> {neighbor}")


show_network(network)