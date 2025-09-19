# While loop sederhana
print("Hitung mundur while:")
counter = 5
while counter > 0:
    print(f"Counter: {counter}")
    counter -= 1  # Kurangi 1
print("Selesai!")

# While untuk input berulang
print("Game tebak angka!")
angka_rahasia = 7
tebakan = 0
percobaan = 0

while tebakan != angka_rahasia:
    tebakan = int(input("Tebak angka 1-10: "))
    percobaan += 1
    
    if tebakan < angka_rahasia:
        print("Terlalu kecil! Coba lagi 📈")
    elif tebakan > angka_rahasia:
        print("Terlalu besar! Coba lagi 📉")
    else:
        print(f"BENAR! 🎉 Kamu berhasil dalam {percobaan} percobaan!")