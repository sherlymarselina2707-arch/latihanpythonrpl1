print(20*"=")
print("Kalkulator Sederhana")
print(20*"=")

print("Pilih menu : ")
print("1. Penjumlahan")
print("2. Pengurangan")
print("3. Perkalian")
print("4. Pembagian")
print("5. Modulus")
print("6. Pangkat")

menu = input("Masukkan Menu kalkulator : ")

if menu == '1':
    angka1 = int(input("Masukkan Angka 1 :"))
    angka2 = int(input("Masukkan Angka 2 :"))
    penjumlahan = angka1 + angka2
    print("hasil penjumlahan adalah = ", penjumlahan)
elif menu == '2':
    angka1 = int(input("Masukkan Angka 1 :"))
    angka2 = int(input("Masukkan Angka 2 :"))
    pengurangan = angka1 - angka2
    print("hasil pengurangan adalah = ", pengurangan)
elif menu == '3':
    angka1 = int(input("Masukkan Angka 1 :"))
    angka2 = int(input("Masukkan Angka 2 :"))
    perkalian = angka1 * angka2
    print("hasil perkalian adalah = ", perkalian)
elif menu == '4':
    angka1 = int(input("Masukkan Angka 1 :"))
    angka2 = int(input("Masukkan Angka 2 :"))
    pembagian = angka1 / angka2
    print("hasil pembagian adalah = ", pembagian)
elif menu == '5':
    angka1 = int(input("Masukkan Angka 1 :"))
    angka2 = int(input("Masukkan Angka 2 :"))
    modulus = angka1 % angka2
    print("hasil modulus adalah = ", modulus)
elif menu == '6':
    angka1 = int(input("Masukkan Angka 1 :"))
    angka2 = int(input("Masukkan Angka 2 :"))
    pangkat = angka1 ** angka2
    print("hasil pangkat adalah = ", pangkat)
else:
    print("menu tidak ada !!")

