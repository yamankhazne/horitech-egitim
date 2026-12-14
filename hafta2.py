takimlar = ["İka", "Roket", "Yapay Zeka"]
basvurular = []

while True:
    ad_girisi = input("Ad Soyad (Çıkmak için 'q'): ").strip()
    if ad_girisi.lower() == "q":
        break

    ad_soyad = ad_girisi.title()

    takim_girisi = input("Takım (İka / Roket / Yapay Zeka): ").strip()
    if takim_girisi.lower() in ["i̇ka", "ika"]:
        takim = "İka"
    else:
        takim = takim_girisi.title()

    try:
        puan = int(input("Teknik Puan (0-100): ").strip())
    except ValueError:
        print("Uyarı: Teknik puan tam sayı olmalıdır!\n")
        continue

    if takim not in takimlar or not (0 <= puan <= 100):
        print("Uyarı: Geçersiz takım veya 0-100 dışında puan girdiniz. Başa dönülüyor...\n")
        continue

    kod_basi = ad_soyad[:3].upper()
    basvuru_kodu = f"{kod_basi}-{puan}"

    if puan >= 70:
        durum = "Asil"
    elif puan >= 50:
        durum = "Hazırlık"
    else:
        durum = "Yedek"

    basvurular.append([basvuru_kodu, ad_soyad, takim, puan, durum])
    print(f"Kayıt eklendi -> Kod: {basvuru_kodu} | Durum: {durum}\n")

asil_listesi = [kayit[1] for kayit in basvurular if kayit[4] == "Asil"]
tum_puanlar = [kayit[3] for kayit in basvurular]

toplam_basvuru = len(basvurular)
ortalama_puan = (sum(tum_puanlar) / toplam_basvuru) if toplam_basvuru > 0 else 0.0

print("\n--- ÖN ELEME RAPORU ---")
print(f"Toplam Başvuru Sayısı: {toplam_basvuru}")
print(f"Ortalama Puan: {ortalama_puan:.2f}")
print(f"Asil Listesi: {asil_listesi}")