#faktorial
n = int(input("Masukkan sebuah bilangan: "))
faktorial = 1 
for i in range(1, n + 1):
    faktorial *= i
    print(f"faktorial ke {i} = {faktorial}")

#while
n = int(input("Masukkan sebuah bilangan: "))
faktorial = 1 
i = 1 
while (i<= n):
    faktorial *= i
    i += 1
print(f"faktorial ke {n} = {faktorial}")