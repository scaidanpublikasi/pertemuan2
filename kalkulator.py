def tampilkan_menu():
    print("\n" + "="*30)
    print("🧮 KALKULATOR SUPER KEREN 🧮")
    print("="*30)
    print("1. ➕ Tambah")
    print("2. ➖ Kurang") 
    print("3. ✖️  Kali")
    print("4. ➗ Bagi")
    print("0. 🚪 Keluar")
    print("="*30)

def hitung(operasi, angka1, angka2):
    if operasi == 1:
        return angka1 + angka2
    elif operasi == 2:
        return angka1 - angka2
    elif operasi == 3:
        return angka1 * angka2
    elif operasi == 4:
        if angka2 != 0:
            return angka1 / angka2
        else:
            return "❌ Error: Gak bisa bagi dengan 0!"

# Program utama - ini yang keren!
print("🎉 Selamat datang di Kalkulator Super!")

while True:
    tampilkan_menu()
    
    try:
        pilihan = int(input("Pilih menu (0-4): "))
        
        if pilihan == 0:
            print("👋 Makasih udah pakai kalkulator kita! Bye bye!")
            break
        elif pilihan in [1, 2, 3, 4]:
            angka1 = float(input("Masukkan angka pertama: "))
            angka2 = float(input("Masukkan angka kedua: "))
            
            hasil = hitung(pilihan, angka1, angka2)
            print(f"🎯 Hasil: {hasil}")
            
            input("Tekan Enter untuk lanjut...")  # Pause sebentar
        else:
            print("❌ Pilihan gak valid! Coba lagi ya!")
    except ValueError:
        print("❌ Input harus angka! Coba lagi!")
    
    print("-" * 40)

print("Program selesai! 🏁")