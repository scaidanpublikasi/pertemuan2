# PROSEDUR - cuma ngerjain sesuatu, gak ngasih hasil
def cetak_biodata(nama, umur, kota):
    print("=" * 20)
    print(f"Nama  : {nama}")
    print(f"Umur  : {umur} tahun")
    print(f"Kota  : {kota}")
    print("=" * 20)

# FUNGSI - ngasih hasil yang bisa dipake
def hitung_luas_persegi(sisi):
    return sisi * sisi

# Cara pakainya
cetak_biodata("Ali", 25, "Jakarta")  # Prosedur - langsung print
luas = hitung_luas_persegi(5)        # Fungsi - dapet hasil 25
print(f"Luas persegi: {luas} cm²")