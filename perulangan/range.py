# range(berhenti) - mulai dari 0
print(list(range(5)))        # [0, 1, 2, 3, 4]

# range(mulai, berhenti) - custom start
print(list(range(2, 8)))     # [2, 3, 4, 5, 6, 7]

# range(mulai, berhenti, step) - custom jarak
print(list(range(0, 10, 2))) # [0, 2, 4, 6, 8] - genap
print(list(range(1, 10, 2))) # [1, 3, 5, 7, 9] - ganjil

# range mundur
print(list(range(10, 0, -1))) # [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]

# range untuk tabel perkalian
print("Tabel perkalian 5:")
for i in range(1, 11):
    print(f"5 x {i} = {5 * i}")