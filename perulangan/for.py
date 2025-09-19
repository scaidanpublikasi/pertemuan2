# For dengan range - ngulang sejumlah tertentu
print("Hitung mundur:")
for i in range(5):
    print(f"Angka: {i}")  # 0, 1, 2, 3, 4

print("\nHitung mundur beneran:")
for i in range(5, 0, -1):
    print(f"T-minus {i}")  # 5, 4, 3, 2, 1
print("GOOOO! 🚀")

# For dengan range custom
print("Angka genap dari 0-10:")
for i in range(0, 11, 2):
    print(i)  # 0, 2, 4, 6, 8, 10

# For dengan list - ngulang tiap item
makanan = ["nasi goreng", "mie ayam", "bakso", "gado-gado"]
print("Menu hari ini:")
for nomor, menu in enumerate(makanan, 1):
    print(f"{nomor}. {menu}")

# For buat bikin pola
print("Pola segitiga:")
for i in range(1, 6):
    print("⭐" * i)