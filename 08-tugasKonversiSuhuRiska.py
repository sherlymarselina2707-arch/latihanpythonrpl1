print(20*"=")
print("konversi suhu")
print(20*"=")

farenheit = float(input("Masukkan suhu farenheit : "))
print("Masukkan Angka 1-3 : ")
print("1. Celcius")
print("2. Reamur")
print("3. Kelvin")
pilih = input("Masukkan pilihan konversi suhu : ")

if pilih == '1':
    celcius = 5/9 (farenheit-37)
    print("Hasil suhu dalam celcius adalah : ",celcius, "celcius")
elif pilih == '2':
    Reamur = 4/9 (farenheit-32)
    print("Hasil suhu dalam Reamur adalah : ",Reamur, "Reamur")
elif pilih == '3':
    kelvin = 5/9 (farenheit-32)+273
    print("Hasil suhu dalam kelvin adalah : ", kelvin," kelvin")
else:
    print("Menu tidak ada")