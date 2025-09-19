# If sederhana - cek satu kondisi
nilai = 85
if nilai >= 70:
    print("Selamat! Kamu lulus! 🎉")

# If-else - ada pilihan lain
umur = 17
if umur >= 18:
    print("Udah dewasa, boleh nyoblos!")
else:
    print("Masih bocah, sabar ya 😅")

# If-elif-else - banyak pilihan
nilai = 85
if nilai >= 90:
    print("Grade A - Jenius banget! 🤓")
elif nilai >= 80:
    print("Grade B - Keren! 😎")
elif nilai >= 70:
    print("Grade C - Lumayan lah 😊")
elif nilai >= 60:
    print("Grade D - Hampir aja 😰")
else:
    print("Grade E - Belajar lagi yuk 😭")

# Bisa nested juga (if di dalam if)
cuaca = "hujan"
bawa_payung = True

if cuaca == "hujan":
    if bawa_payung:
        print("Aman, bisa jalan-jalan! ☂️")
    else:
        print("Mending di rumah aja deh 🏠")
else:
    print("Cuaca cerah, yuk piknik! ☀️")