print(""" 
    1: ağ yükleme (load network)
    2: yönlü/yönsüz seçimi
    3: kaynak düğüm seçimi
    4: sonuçları göster
    5: ağı çiz
    0: çıkış
    """)


while True:
    raw_answer = input("seçim: ").strip()
    try:
        answer = int(raw_answer)
        break
    except ValueError:
        print("Lütfen geçerli bir tam sayı girin.")


if 1 <= answer <= 5:
    print("henüz hazır değil")
elif answer == 0:
    print("görüşmek üzere")
else:
    print("geçersiz giriş")