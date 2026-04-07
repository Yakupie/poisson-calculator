def giris():
    print("-"*7 + " Poisson Olasilik Hesaplama " + "-"*7)
    print("1) (P = X) Hesaplama")
    print("2) (P <= X) Hesaplama")
    print("3) (P >= X) Hesaplama")
    secim = int(input("Seciminizi Yapin: "))
    verileriAl(secim)

e = 2.7182818284

def faktoriyel(n):
    sonuc = 1
    for i in range(1, n+1):
        sonuc *= i
    return sonuc

def hesapla(lambda_sayisi, x_degeri):
    return (e ** (-lambda_sayisi) * (lambda_sayisi ** x_degeri)) / faktoriyel(x_degeri)

def verileriAl(secim):
    lambda_sayisi = float(input("Lambda (Ortalamayi Girin): "))
    x_degeri = int(input("X Degerini Girin: "))

    if secim == 1:
        sonuc = hesapla(lambda_sayisi, x_degeri)
        print("P(X =", x_degeri, ") =", sonuc)

    elif secim == 2:
        toplam = 0
        for i in range(0, x_degeri + 1):
            toplam += hesapla(lambda_sayisi, i)
        print("P(X <=", x_degeri, ") =", toplam)

    elif secim == 3:
        toplam = 0
        for i in range(x_degeri, 100):
            toplam += hesapla(lambda_sayisi, i)
        print("P(X >=", x_degeri, ") =", toplam)

    else:
        print("Hatali secim!")

giris()