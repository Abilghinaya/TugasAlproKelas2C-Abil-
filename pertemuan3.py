# 1 Membuat dan menggunakan variable: Buat variable var, nilai dan nama_mahasiswa seperti contoh
var = 'Kali dalam sehari'
nilai = 3
nama_mahasiswa = 'Rusdi rutin joged suges, sebanyak'
print(nama_mahasiswa)
print(nilai)
print(var)
print(nama_mahasiswa, nilai, var)

# 2 Membuat dan menggunakan variable: buat variable Nama dengan nilai “Budi”, tampilkan veriabel nama
nama = 'Budi'
Nama = "Budi"
print(nama)
print(Nama)

# 3 Memasukkan nilai baru ke variable yang sudah ada: Buat variable umur, kemudian beri nilai baru ke variable umur, seperti contoh
umur = 18
umur = 20
print("Umur saya dulu adalah ", umur)

UMUR = int(input("Masukkan umur anda: "))
print("Umur saya sekarang adalah ", UMUR)

# 4 Memasukkan nilai baru ke variable yang sudah ada: buat variable Tabungan, beri nilai baru ke variable Tabungan kemudian tampilkan hasilnya
tabungan = 500_000
tabungan = 1_000_000
print("Tabungan saya pada tahun 2020: ", tabungan)

TABUNGAN = int(input("Nominal tabungan anda sekarang: "))
print("Tabungan saya pada tahun 2026: ", TABUNGAN)

# 5 Shortcut Operator
Angka = 20
Angka += 2
print(Angka)

# 6 Solving Simple Mathematical Problem
# - luas lingkaran
r = float(input("Nilai jari-jari lingkaran: "))
r = (r**2)
print("Luas lingkaran: ", 3.14 * r)

# - kalkulator belanja
print("===TOKO FUAD ANJAY===")
nama = input("Masukkan nama barang: ")
harga = float(input("Masukkan harga barang: "))
jumlah = int(input("Masukkan jumlah barang: "))

total_harga = harga * jumlah
total_harga *= 1.05
print("Total belanja: Rp.", total_harga)
user = int(input("Nominal yang dibayar: Rp. "))
print("Rp.", user - total_harga)

# 7 Kuis 3
ayu = 2_000_000
bagus = 1_500_000
citra = 900_000
print(ayu, bagus, citra)
jumlah_tabungan = ayu + bagus + citra
print("Jumlah tabungan adalah Rp. ", jumlah_tabungan)

# 8 Kuis 4
kilometer = 15.75
mil = 9.35
print(kilometer, "Km")
print(mil, "Mil")
Mil_to_Kilometer = mil * 1.16
Kilometer_to_Mil = kilometer / 1.16
print(round(Mil_to_Kilometer, 2), "Km")
print(round(Kilometer_to_Mil, 2), "Mil")

# 9 Kuis 5
x = float(input("Masukkan niai x: "))
y = 3*(x**3) - 2*(x**2) + 3*x - 1
print("y = ", y)
