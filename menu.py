while True:
    print(""" 
    1: load network (ağı yükle)
    2: yönlü/yönsüz seçimi
    3: kaynak düğüm seçimi
    4: sonuçları göster
    5: ağı çiz
    0: çıkış
    """)

    raw_answer = input("seçim: ").strip()
    try:
        answer = int(raw_answer)
        if 1 <= answer <= 5:
            print("henüz hazır değil")
        elif answer == 0:
            print("görüşmek üzere")
            break
        else:
            print("geçersiz giriş")
            
    except ValueError: #kullanıcı harf, boşluk, sembol gibi değerler girdiğinde value error alıp bu kısma yakalanacak.
        print("Lütfen geçerli bir tam sayı girin.")
