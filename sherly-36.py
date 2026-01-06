print("=====Program Menghitung Gaji Karyawan=====")
nama = input("Masukkan Nama Karyawan: ")
golongan = input("Masukkan Golongan (A/B/C): ")
lamaBekerja = int(input("Masukkan Lama Bekerja : "))

if golongan == "A":
    gajiPokok = 5000000
elif golongan == "B":
    gajiPokok = 4000000
elif golongan == "C":
    gajiPokok = 3000000
else: 
    print("golongan tidak valid")

if lamaBekerja >= 5:
    tunjangan = gajiPokok * 0.1
elif lamaBekerja >= 2:
    tunjangan = gajiPokok * 0.05

pajak = (gajiPokok+tunjangan)*0.05

TotalGaji = gajiPokok + tunjangan - pajak

print("=== invoice gaji ===")
print("Nama karyawan:", nama)
print("Golongan     :", golongan)
print("Lama Bekerja :", lamaBekerja)
print(f"Gaji Pokok  : {gajiPokok}")
print(f"Tunjangan   : {tunjangan}")
print(f"Pajak       :{pajak}")
print("gaji_yang_diterima_ : _ {total gaji}")