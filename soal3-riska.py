#soal 3 faktorial
n = int(input("Masukkan angka: "))
faktorial = 1 
for i in range(1, n + 1):
    faktorial *= 1
    print(f"faktorial dari {n} adalah {faktorial}")