# ==============================
# KAFE SİPARİŞ VE STOK TAKİBİ
# ==============================
# Bu program küçük bir kafenin sipariş ve stok takibini yapar.
# Sipariş kayıtları sözlüklerden oluşan liste yapısında tutulur.
# Kullanıcı sipariş ekleyebilir, listeleyebilir,
# ürün arayabilir ve toplam ciroyu hesaplayabilir.

# Sipariş kayıtlarını tutacak liste
siparisler = [
    {
        "urun": "Latte",
        "adet": 2,
        "fiyat": 120,
        "stok": 13
    },
    {
        "urun": "Türk Kahvesi",
        "adet": 1,
        "fiyat": 60,
        "stok": 20
    }
]


def siparis_ekle():
    urun = input("Ürün adı: ")

    try:
        adet = int(input("Adet: "))
        fiyat = float(input("Birim fiyat: "))
        stok = int(input("Mevcut stok: "))

    except ValueError:
        print("Lütfen sayı değerleri giriniz.")
        return

    if adet > stok:
        print("Yetersiz stok! Sipariş eklenemedi.")
        return

    kayit = {
        "urun": urun,
        "adet": adet,
        "fiyat": fiyat,
        "stok": stok - adet
    }

    siparisler.append(kayit)
    print("Sipariş başarıyla eklendi.")



def siparisleri_listele():
    if len(siparisler) == 0:
        print("Henüz sipariş bulunmamaktadır.")
        return

    print("\n===== SİPARİŞ LİSTESİ =====")

    for siparis in siparisler:
        print("--------------------")
        print("Ürün:", siparis["urun"])
        print("Adet:", siparis["adet"])
        print("Fiyat:", siparis["fiyat"])
        print("Kalan Stok:", siparis["stok"])



def urun_ara():
    aranan = input("Aranacak ürün adı: ")

    bulundu = False

    for siparis in siparisler:
        if aranan.lower() in siparis["urun"].lower():
            print("\nÜrün bulundu!")
            print("Ürün:", siparis["urun"])
            print("Adet:", siparis["adet"])
            print("Fiyat:", siparis["fiyat"])
            print("Kalan Stok:", siparis["stok"])
            bulundu = True

    if bulundu == False:
        print("Ürün bulunamadı.")


def ciro_hesapla():
    toplam = 0

    for siparis in siparisler:
        toplam += siparis["adet"] * siparis["fiyat"]

    print("Toplam ciro:", toplam, "TL")

# Menü
while True:
    print("\n===== KAFE YÖNETİM SİSTEMİ =====")
    print("1 - Sipariş Ekle")
    print("2 - Siparişleri Listele")
    print("3 - Ürün Ara")
    print("4 - Toplam Ciro")
    print("5 - Çıkış")

    secim = input("Seçiminizi yapınız: ")

    if secim == "1":
        siparis_ekle()

    elif secim == "2":
        siparisleri_listele()

    elif secim == "3":
        urun_ara()

    elif secim == "4":
        ciro_hesapla()

    elif secim == "5":
        print("Program kapatılıyor...")
        break

    else:
        print("Geçersiz seçim!")