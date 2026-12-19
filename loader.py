import csv
import json


def load_network(path):
    if path.endswith(".csv"):
        return load_csv(path)
    elif path.endswith(".json"):
        return load_json(path)
    else:
        print("Unsupported file type, use .csv or .json (Desteklenmeyen dosya türü, .json veya .csv yükleyin)")
        return None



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



def load_json(path):
    network = dict()

    with open(path, encoding="utf-8") as file:
        data = json.load(file)

    for edge in data["edges"]:
        from_node = edge[0]
        to_node = edge[1]

        if from_node not in network:
            network[from_node] = set()
        if to_node not in network:
            network[to_node] = set()

        network[from_node].add(to_node)

    return network