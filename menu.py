from loader import load_network
from report import show_network, show_network_load_summary, show_correlations, show_metrics
from centrality import build_graph, directed_metrics, undirected_metrics
from nrp import compute_nrp, unreachable_nodes
from correlation import correlate_all, best_metric
from drawing import draw_network



def print_menu():
    
    print(""" 
    1: Load Network (ağı yükle)
    2: Show Network (ağı göster)
    3: Centrality Metrics (merkezilik metrikleri)
    4: Critical Node Analysis (kritik düğüm analizi)
    0: Exit (çıkış)
    """)


def run_menu():

    network = None

    while True:
        print_menu()
        
        raw_answer = input("seçim: ").strip()    
        try:
            answer = int(raw_answer)
        except ValueError: #kullanıcı harf, boşluk, sembol gibi değerler girdiğinde value error alıp bu kısma yakalanacak.
            print("Lütfen geçerli bir tam sayı girin.")
            continue

        if answer == 1:
            path = input("Paste file path (Dosya yolunu yapıştırın): " ).strip()
            network = load_network(path) 
            if network is not None:       
                print("The network loaded successfully (ağ başarıyla yüklendi)")


        elif answer == 2:
            if network is None:
                print("Load a network first (önce bir ağ yükleyin)")
                continue
            show_network_load_summary(network)
            show_network(network)
            draw_network(network)


        elif answer == 3:
            if network is None:
                print("Load a network first (önce bir ağ yükleyin)")
                continue

            direction = input("Directed or undirected (yönlü/yönsüz)? d/u : ").strip()
            graph = build_graph(network)

            if direction == "d":
                metrics = directed_metrics(graph)
            elif direction == "u":
                metrics = undirected_metrics(graph)
            else:
                print("Invalid response (geçersiz cevap)")
                continue

            show_metrics(metrics)

        elif answer == 4:
            if network is None:
                print("Load a network first (önce bir ağ yükleyin)")
                continue

            direction = input("Directed or undirected (yönlü/yönsüz)? d/u : ").strip()
            if direction != "d" and direction != "u":
             print("Invalid response (geçersiz cevap)")
             continue

            source = input("Source node (kaynak düğüm): ").strip()
            if source not in network:
                print("The network is not include this source (ağda böyle bir düğüm bulunamadı)")
                continue

            missing = unreachable_nodes(network, source)
            if missing: #if len(missing) > 0
                print("These nodes are not connected to the source and are excluded " "(bu düğümler kaynağa bağlı değil, hesaba katılmadı):", missing)

            graph = build_graph(network)
            if direction == "d":
                metrics = directed_metrics(graph)
            elif direction == "u":
                metrics = undirected_metrics(graph)

            nrp = compute_nrp(network, source)
            results = correlate_all(metrics, nrp)
            
            show_correlations(results, best_metric(results))
            draw_network(network, nrp, source)

        elif answer == 0:
            print("görüşmek üzere")
            break
        else:
            print("geçersiz giriş")
                
        
