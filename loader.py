import csv


def load_csv(path):

    network = dict()

    with open(path, encoding="utf-8") as file:
        reader = csv.DictReader(file) 
        for row in reader:
            from_node = row["source"]
            to_node = row["target"]

            if from_node not in network:
                network[from_node] = set()
            if to_node not in network:
                network[to_node] = set()

            network[from_node].add(to_node)

    return network
