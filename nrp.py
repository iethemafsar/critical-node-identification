from collections import deque

def reachable_from(network, source, failed):
    if source == failed: #eğer kaynak söküldüyse direkt kararır
        return set()

    visited = {source} #güç ulaşan düğümleri tuttuğumuz küme
    queue = deque([source]) #bekleme sırası
    
    while queue:
        u = queue.popleft()
        for v in network[u]:
            if v !=failed and v not in visited:
                visited.add(v)
                queue.append(v)
    return visited


def compute_nrp(network, source):
    connected = reachable_from(network, source, None)
    total = len(connected)
    nrp ={}

    for node in connected:
        reached = reachable_from(network, source, node)
        nrp[node] = (total - len(reached)) / total

    return nrp



def unreachable_nodes(network, source): #kopuk düğümleri bulur, başta uyarı için
    connected = reachable_from(network, source, None)
    return set(network) - connected
