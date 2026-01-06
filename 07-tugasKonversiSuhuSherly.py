print(20*"=")
print("Konversi Suhu")
print(20*"=")

kelvin = float(input("Masukkan suhu kelvin : "))
print("Masukkan Angka 1-3 : ")
print("1. Celcius")
print("2. Reamur")
print("3. Farenheit")
pilih = input("Masukkan pilihan konversi suhu : ")

if pilih == '1':
    Celcius = kelvin - 273
    print("Hasil suhu dalam Celcius adalah : ", Celcius, "Celcius")
elif pilih == '2':
    Reamur = (4/5)*(kelvin - 273)
    print("Hasil suhu dalam Reamur adalah : ", Reamur, "Reamur")
elif pilih == '3':
    Farenheit = (kelvin - 273)*(9/5) + 32
    print("Hasil suhu dalam Farenheit adalah : ", Farenheit, "Farenheit")
else:
    print("Menu tidak ada")