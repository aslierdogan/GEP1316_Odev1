# Kullanıcıdan ürün adını metin (str) olarak alıyoruz
urun_adi = input("Ürün adını girin: ")

# Girdileri ondalıklı sayıya (float) dönüştürüyoruz
maliyet_fiyati = float(input("Maliyet fiyatını girin (TL): "))
satis_fiyati = float(input("Satış fiyatını girin (TL): "))
kdv_orani = float(input("KDV oranını girin (% olarak, örn. 20): "))

# Net kâr ve kâr marjı yüzdesini hesaplıyoruz
net_kar = satis_fiyati - maliyet_fiyati
kar_marji = (net_kar / satis_fiyati) * 100

# KDV dahil satış tutarını hesaplıyoruz
kdv_dahil_fiyat = satis_fiyati * (1 + kdv_orani / 100)

# Net kârın sıfırdan büyük olup olmadığını kontrol edip mantıksal (bool) değer üretiyoruz
karli_mi = net_kar > 0

# Sonuçları biçimli metin (f-string) ile ekrana yazdırıyoruz
print(f"\n--- {urun_adi} Hesaplama Özeti ---")
print(f"Net Kâr: {net_kar:.2f} TL")
print(f"Kâr Marjı: %{kar_marji:.2f}")
print(f"KDV Dahil Fiyat: {kdv_dahil_fiyat:.2f} TL")
print(f"Ürün kârlı mı?: {karli_mi}")
