print(20*"=")
print("progam kelulusan siswa")
print(20*"=")

absen = float(input("Masukkan Absen siswa : "))
nama = input("Masukkan nama : ")
mataPelajaran = input("Masukkan Nama Mata pelajaran : ")
nilaiAbsen = float(input("Masukkan Nilai Absen : "))
nilaiTugas = float(input("Masukkan Nilai Tugas : "))
nilaiUts = float(input("Masukkan Nilai Uts : "))
nilaiUas = float(input("Masukkan Nilai Uas : "))

nilaiAkhir = (0.2*nilaiAbsen) + (0.25*nilaiTugas)+(0.25*nilaiUts) + (0.3*nilaiUas)

if nilaiAkhir >= 81:
    grade = 'A'
elif nilaiAkhir >= 75:
    grade = 'B'
elif nilaiAkhir >= 60:
    grade = 'C'
elif nilaiAkhir >= 41:
    grade = 'D'
else :
    grade = 'E'
print("Absen Siswa : ", absen)
print("Nama Siswa : ", nama)
print("Mata Pelajaran : ", mataPelajaran)
print("Nilai Akhir Siswa : ", nilaiAkhir)
print("Grade Siswa : ", grade)
