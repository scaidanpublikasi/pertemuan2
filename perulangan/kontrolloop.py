# Break - keluar paksa dari loop
print("Cari angka 5:")
for i in range(10):
    if i == 5:
        print(f"Ketemu! Angka {i}")
        break  # Keluar dari loop
    print(f"Belum ketemu, sekarang di angka {i}")

# Continue - skip ke iterasi berikutnya
print("Angka ganjil dari 1-10:")
for i in range(1, 11):
    if i % 2 == 0:  # Kalau genap
        continue    # Skip, lanjut ke angka berikutnya
    print(i)  # Cuma print yang ganjil: 1, 3, 5, 7, 9

# Break dan continue dalam while
print("Hitung cuma angka ganjil sampai 15:")
angka = 0
while angka < 20:
    angka += 1
    if angka > 15:
        break      # Stop kalau udah > 15
    if angka % 2 == 0:
        continue   # Skip angka genap
    print(angka)   # Cuma print 1, 3, 5, 7, 9, 11, 13, 15