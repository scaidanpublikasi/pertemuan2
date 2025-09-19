# Fungsi yang ngasih hasil balik
def kali(a, b):
    return a * b

def cek_genap(angka):
    if angka % 2 == 0:
        return True
    else:
        return False

# Pakai return valuenya
hasil_kali = kali(4, 5)
print(f"4 x 5 = {hasil_kali}")  # 4 x 5 = 20

print(f"8 itu genap? {cek_genap(8)}")   # 8 itu genap? True
print(f"7 itu genap? {cek_genap(7)}")   # 7 itu genap? False

# Bisa langsung dipake di kondisi
angka_cek = 12
if cek_genap(angka_cek):
    print(f"{angka_cek} adalah angka genap! ✅")
else:
    print(f"{angka_cek} adalah angka ganjil! ❌")