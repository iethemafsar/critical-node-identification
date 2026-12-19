from loader import load_network
from report import show_network, show_network_load_summary



def print_menu():
    
    print(""" 
    1: Load Network (ağı yükle)
    2: Directed / Undirected (yönlü/yönsüz seçimi)
    3: Select Source (kaynak düğüm seçimi)
    4: Show Results (sonuçları göster)
    5: Draw Network (ağı çiz)
    0: Exit (çıkış)
    """)


def run_menu():

    network = None

    while True:
        print_menu()
        raw_answer = input("seçim: ").strip()
        try:
            answer = int(raw_answer)
            if answer == 1:
                path = input("Paste file path (Dosya yolunu yapıştırın): " ).strip()
                network = load_network(path) 
                if network is not None:       
                    show_network_load_summary(network)
                    show_network(network)
            elif 2 <= answer <= 5:
                print("henüz hazır değil")
            elif answer == 0:
                print("görüşmek üzere")
                break
            else:
                print("geçersiz giriş")
                
        except ValueError: #kullanıcı harf, boşluk, sembol gibi değerler girdiğinde value error alıp bu kısma yakalanacak.
            print("Lütfen geçerli bir tam sayı girin.")
