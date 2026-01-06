print("===== program Warung Sederhana =====")

print("1. Bakso         = Rp. 20000")
print("2. Mi Ayam       = Rp. 15000")
print("3. Sate Ayam     = Rp. 25000")
print("4. Es Teh        = Rp. 5000")
print("5. Es Jeruk      = Rp. 6000")
print("6. sod Gembira   = Rp. 10000")

pilihan = int (input("pilih Menu yang ada Di atas : "))
jumlah  = int (input("Masukkan Jumlah Pesanan :  "))

if pilihan == 1 :
    nama_menu = "Bakso"
    harga = 20000
elif pilihan == 2 :
    nama_menu = "Mi Ayam"
    harga = 15000
elif pilihan == 3 :
    nama_menu = "sate Ayam"
    harga = 25000
elif pilihan == 4 :
    nama_menu = " Es Teh"
    harga = 5000
elif pilihan == 5 :
    nama_menu = "Es Jeruk"
    harga = 6000
elif pilihan == 6 :
    nama_menu = "Soda Gembira"
    harga = 10000
else:
    print("pilihan tidak tersedia !!")

total = harga * jumlah

if total > 50000 :
    diskon = total * 0.15
else:
    diskon = 0

total_bayar = total - diskon

print("print struk penjualan =====")
print(f"{jumlah}*{nama_menu}(Rp{harga})")
print(f"Total sebelum diskon : Rp.{total}")
print(f"Diskon :Rp.{diskon}")
print(f"Total Bayar :Rp.{int(total_bayar)}")
print("===== Terimakasih telah berbelanja =====")