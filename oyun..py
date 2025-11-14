import random
import json
import os

dosya = "skorlar.json"

adam = [
    """
     ------
     |    |
          |
          |
          |
          |
    =========
    """,
    """
     ------
     |    |
     O    |
          |
          |
          |
    =========
    """,
    """
     ------
     |    |
     O    |
     |    |
          |
          |
    =========
    """,
    """
     ------
     |    |
     O    |
    /|    |
          |
          |
    =========
    """,
    """
     ------
     |    |
     O    |
    /|\\   |
          |
          |
    =========
    """,
    """
     ------
     |    |
     O    |
    /|\\   |
    /     |
          |
    =========
    """,
    """
     ------
     |    |
     O    |
    /|\\   |
    / \\   |
          |
    =========
    """
]

def skor_yukle():
    if os.path.exists(dosya):
        with open(dosya, "r") as f:
            return json.load(f)
    return []

def skor_kaydet(isim, puan):
    skorlar = skor_yukle()
    skorlar.append({"isim": isim, "puan": puan})
    skorlar = sorted(skorlar, key=lambda x: x["puan"], reverse=True)[:5]
    with open(dosya, "w") as f:
        json.dump(skorlar, f, indent=2)

def islem_uret():
    tur = random.choice(["+", "-", "*", "/"])
    if tur == "/":
        b = random.randint(1, 10)
        a = b * random.randint(1, 10)
    else:
        a = random.randint(1, 10)
        b = random.randint(1, 10)
    return a, b, tur

def sonuc_bul(a, b, islem):
    if islem == "+": return a + b
    elif islem == "-": return a - b
    elif islem == "*": return a * b
    elif islem == "/": return a // b

def oyun():
    kelimeler = ["armut", "ananas", "karpuz", "avokado", "cilek", "kedi", "kopek", "balik", "marti", "bilgisayar", "mühendislik", "python", "yazilim", "veritabani"]
    kelime = random.choice(kelimeler)
    gorunen = ["_"] * len(kelime)
    hak = 6
    puan = 0
    dogru_seri = 0

    print(" İşlem + Kelime Tahmin Oyunu ")
    print("Her doğru işlem sonrası harf tahmini yapabilirsin.")
    print("3 doğru işlemde 1 bonus harf açılır! ")

    while hak > 0 and "_" in gorunen:
        a, b, islem = islem_uret()
        print(f"\nSoru: {a} {islem} {b} = ?")

        try:
            cevap = int(input("Cevabın: "))
        except:
            print(" Sayı gir lütfen.")
            continue

        if cevap == sonuc_bul(a, b, islem):
            print(" Doğru!")
            puan += 10
            dogru_seri += 1

            if dogru_seri == 3:
                print(" BONUS! Bir harf açıldı!")
                dogru_seri = 0
                acilacak = random.choice([i for i, h in enumerate(gorunen) if h == "_"])
                gorunen[acilacak] = kelime[acilacak]

            print("Kelime:", " ".join(gorunen))
            harf = input("Bir harf tahmin et: ").lower()

            if harf in kelime:
                for i in range(len(kelime)):
                    if kelime[i] == harf:
                        gorunen[i] = harf
                print(" Harf doğru!")
            else:
                print(" Harf yanlış!")
                hak -= 1
                print(adam[6 - hak])

        else:
            print(" Yanlış cevap.")
            hak -= 1
            dogru_seri = 0
            print(adam[6 - hak])

        print(f"Kalan hak: {hak}")

    if "_" not in gorunen:
        print(f"\n Tebrikler! Kelime: {kelime}")
        puan += 30
    else:
        print(f"\n Oyun bitti! Kelime: {kelime}")
        puan -= 10

    print(f"Toplam puanın: {puan}")
    isim = input("Adını yaz: ")
    skor_kaydet(isim, puan)

    print("\n En Yüksek 5 Skor:")
    for s in skor_yukle():
        print(f"{s['isim']}: {s['puan']}")

oyun()
