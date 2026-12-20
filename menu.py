from loader import load_network
from report import show_network, show_network_load_summary
from centrality import build_graph, directed_metrics, undirected_metrics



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
                show_network_load_summary(network)
                show_network(network)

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

            print(metrics)
            
        elif 2 <= answer <= 4:
            print("henüz hazır değil")
        elif answer == 0:
            print("görüşmek üzere")
            break
        else:
            print("geçersiz giriş")
                
        
