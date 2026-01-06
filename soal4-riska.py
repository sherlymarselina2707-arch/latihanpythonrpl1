#soal 4 tabel perkalian
n = int(input("Masukkan angka: "))
for i in range(1, n + 1):
    for j in range(1, n + 1):
        print(f"{i*j:4}", end=" ")
    print()