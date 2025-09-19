a = 10
b = 3

print(a + b)    # 13 - tambah biasa
print(a - b)    # 7  - kurang biasa
print(a * b)    # 30 - kali biasa
print(a / b)    # 3.333... - bagi biasa (hasil float)
print(a // b)   # 3 - bagi bulatkan ke bawah (hasil integer)
print(a % b)    # 1 - sisa bagi (modulo) - berguna banget!
print(a ** b)   # 1000 - pangkat (10 pangkat 3)

# Modulo berguna buat cek genap/ganjil
angka = 7
if angka % 2 == 0:
    print("Genap")
else:
    print("Ganjil")  # Yang ini yang keluar