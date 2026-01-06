#soal 2 jumlah bilangan
n = int(input("Masukkan angka: "))
jumlah = 0
for i in range(1, n + 1):
    jumlah += i
    print(f"Jumlah dari 1 sampai {n} adalah {jumlah}")