import csv
import json


def load_network(path):
    
    try:
        if path.endswith(".csv"):
            network = load_csv(path)
        elif path.endswith(".json"):
            network = load_json(path)
        else:
            print("Unsupported file type, use .csv or .json (Desteklenmeyen dosya türü, .json veya .csv yükleyin)")
            return None

        if len(network) == 0:
            raise ValueError("No edges in file (dosyada hiç kenar yok)")
        return network
        
    except FileNotFoundError:
        print(f"File not found (dosya bulunamadı): {path}")
        return None
    except json.JSONDecodeError:
        print(f"File is corrupted (dosya bozuk): {path}")
        return None
    except ValueError as error:
        print(error)
        return None
    except KeyError as error:
        print(f"Missing column or key (eksik sütun veya anahtar): {error}")
        return None


def load_csv(path):
    network = dict()

    with open(path, encoding="utf-8") as file: #dosya açık
        reader = csv.DictReader(file) 
        for row in reader:
            from_node = row["source"]
            to_node = row["target"]
            add_edge(network, from_node, to_node)       

    return network



def load_json(path):
    network = dict()

    with open(path, encoding="utf-8") as file: #tek seferde çekti
        data = json.load(file)

    for edge in data["edges"]:
        if len(edge) != 2:
            raise ValueError(f"Edge must have 2 nodes (kenarın 2 ucu olmalı): {edge}")
        from_node = edge[0]
        to_node = edge[1]
        add_edge(network, from_node, to_node)

    return network



def add_edge(network, from_node, to_node): #okunan kenarları sözlüğe ekler
    if not from_node or not to_node :
        raise ValueError(f"Empty field (Boş değer)")
    
    if from_node == to_node:
        raise ValueError(f"Node connected to itself (düğüm kendi kendine bağlı): {from_node}")
    
    if from_node not in network: #uç düğümler de gözden kaçmaz burası sayesinde
        network[from_node] = set()
    if to_node not in network:
        network[to_node] = set()
    #düğüm sözlükte yoksa boş komşu kümesiyle eklenir

    network[from_node].add(to_node)