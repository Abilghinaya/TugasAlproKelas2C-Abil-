# 1. Comparison Operator
a = 10
b = 5
print("a == b:", a == b)
print("a != b:", a != b)
print("a > b:", a > b)
print("a < b:", a < b)
print("a >= b:", a >= b)
print("a <= b:", a <= b)

# 2. kuis 11
n = int(input("Masukkan angka: "))

if n > 100:
    print(True)
else:
    print(False)

# 3. Conditional statement: if tunggal
nilai = int(input("Masukkan nilai: "))

if nilai >= 75:
    print("Anda Lulus")

# 4. Conditional statement: rangkain if
nilai = int(input("Masukkan nilai: "))

if nilai >= 90:
    print("Grade A")

if nilai >= 80:
    print("Grade B")    

if nilai >= 70:
    print("Grade C")

# 5. Conditional statement: if-else
angka = int(input("Masukkan angka: "))

if angka % 2 == 0:
    print("Angka genap")
else:
    print("Angka ganjil")

# 6. Conditional statement: if-elif-else
nilai = int(input("Masukkan nilai: "))

if nilai >= 90:
    print("Grade A")
elif nilai >= 80:
    print("Grade B")
elif nilai >= 70:
    print("Grade C")
else:
    print("Grade D")

# 7. Membandingkan 2 angka input
a = int(input("Masukkan angka pertama: "))
b = int(input("Masukkan angka kedua: "))

if a > b:
    print("Angka pertama lebih besar")
elif a < b:
    print("Angka kedua lebih besar")
else:
    print("Kedua angka sama")

# 8. kuis 12
angka1 = int(input("Masukkan angka pertama: "))
angka2 = int(input("Masukkan angka kedua: "))
angka3 = int(input("Masukkan angka ketiga: "))

terbesar = max(angka1, angka2, angka3)

print("Angka terbesaradalah :", terbesar)

# 9. Fungsi max
a = 10
b = 25
c = 15

hasil = max(a, b, c)

print("Nilai terbesar adalah :", hasil)

# 10. kuis 13
pendapatan = float(input("masukkan pendapatan tahunan anda :"))

if pendapatan <= 60000000:
    pajak = pendapatan * 0.5
elif pendapatan <= 250000000:
    pajak = pendapatan * 0.15
elif pendapatan <= 500000000:
    pajak = pendapatan * 0.25
else:
    pajak = pendapatan * 0.30

print("Pajak penghasilan yang harus anda bayar adalah", pajak, "rupiah")\