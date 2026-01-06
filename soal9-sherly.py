#menampilkan deret fibonacci sebamnak n suku
n = int(input("Masukkan jumlah suku fibonacci: "))
a, b = 0, 1
print("Deret fibonacci:")
for i in range(n):
    print(a, end=" ")
    a, b = b, a + b