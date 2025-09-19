# Operator logika: and, or, not
hujan = True
bawa_payung = False

print(hujan and bawa_payung)  # False - hujan DAN bawa payung
print(hujan or bawa_payung)   # True  - hujan ATAU bawa payung
print(not hujan)              # False - TIDAK hujan

# Contoh real life
umur = 20
punya_sim = True
punya_motor = True

boleh_bawa_motor = umur >= 17 and punya_sim and punya_motor
print(boleh_bawa_motor)  # True - semua syarat terpenuhi!

# Contoh lain - masuk bioskop
umur = 16
film_dewasa = True
dampingi_ortu = False

boleh_nonton = not film_dewasa or (film_dewasa and umur >= 17) or dampingi_ortu
print(boleh_nonton)  # False - gak boleh nonton film dewasa sendirian