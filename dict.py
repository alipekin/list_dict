

# 1) Sözlük oluşturma
ogrenci = {
    "ad": "Ali",
    "soyad": "Pekin",
    "yas": 20,
    "bolum": "Bilgisayar Mühendisliği"
}

print("Başlangıç sözlüğü:", ogrenci)



# 2) Anahtarla erişim (key)
print("Ad       :", ogrenci["ad"])
print("Soyad    :", ogrenci["soyad"])
print("Yaş      :", ogrenci["yas"])
print("Bölüm    :", ogrenci["bolum"])

# 3) get() ile erişim (hata vermeden)
print("get('ad')      :", ogrenci.get("ad"))
print("get('numara')  :", ogrenci.get("numara"))          
print("get('numara', 'yok'):", ogrenci.get("numara", "yok")) 

# 4) Yeni alan ekleme
ogrenci["numara"] = "2025001"
print("Numara eklendi:", ogrenci)

# 5) Var olan alanı güncelleme
ogrenci["yas"] = 21
print("Yaş güncellendi:", ogrenci)

# 7) pop() ile anahtara göre silme
silinen = ogrenci.pop("danisman")
print("pop('danisman') ile silinen:", silinen)
print("pop sonrası sözlük:", ogrenci)

# 8) del ile silme
del ogrenci["numara"]
print("del ogrenci['numara'] sonrası:", ogrenci)

# 9) popitem() ile son elemanı silme
anahtar, deger = ogrenci.popitem()
print("popitem() ile silinen (anahtar, değer):", (anahtar, deger))
print("popitem sonrası sözlük:", ogrenci)

print("\n--- ANAHTARLAR, DEĞERLER, ELEMANLAR ---")

# 10) keys(), values(), items()
print("Anahtarlar (keys):", list(ogrenci.keys()))
print("Değerler (values):", list(ogrenci.values()))
print("Elemanlar (items):", list(ogrenci.items()))

# 11) Sadece anahtarlarla
print("Sadece anahtarlar:")
for k in ogrenci:
    print("  ->", k)

# 12) Anahtar ve değeri birlikte
print("\nAnahtar ve değer birlikte:")
for k, v in ogrenci.items():
    print(f"  {k:10} : {v}")

# 13) Anahtar var mı?
print("'ad' anahtarı var mı?       ", "ad" in ogrenci)
print("'numara' anahtarı var mı?   ", "numara" in ogrenci)

# 14) clear() ile tamamen temizleme
ogrenci.clear()
print("clear() sonrası sözlük:", ogrenci)  # {}
