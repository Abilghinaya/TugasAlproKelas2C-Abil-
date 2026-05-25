# 1 Membuat fungsi input kemudian tampilkan ke konsol
hytam = input("Hai Nama saya...")
legam = input("Saya sedang suka lagu...")
print("Woww!!", hytam, "Suka", legam)
print(type(hytam))
print(type(legam))

aww = int(input("Angka keberuntungan anda berapa? "))
print(type(aww))

# 2 Membuat fungsi input dengan argumen
# - Argumen sederhana
def guru(nama):
    print("Guru ini bernama", nama)

guru("yanto")

# - Argumen keyword
def pegawai(nama, status):
    print("Nama pegawai ini adalah: ", nama)
    print("Status: ", status)

pegawai(nama= "budi", status= "jomblo")
pegawai(status= "paparazi", nama= "watman")

# - Argummen default
def boss(nama, status= "menikah", istri= 3):
    print("Nama boss ini adalah: ", nama)
    print("Status: ", status)
    print("Istri", istri)

boss("tatang")
boss("maman", istri= 5)

# 3 Memahami hasil dari fungsi input
hama = input("Masukkan angka: ")
print(type(hama))
hama = int(input("Masukkan angka: "))
print(type(hama))
hama = float(input("Masukkan angka: "))
print(type(hama))
hama = bool(input("Masukkan angka: "))
print(type(hama))

# 4 Mengkonversi tipe data 1: Membuat konversi tipe data float pada input
wak = float(input("Masukkan angka: "))
waw = float(input("Masukkan angka kedua kalinya: "))
print(wak)
print(waw)

# 5 Mengkonversi tipe data 2: Membuat program menghitung sisi miring segitiga dengan variabel hypo untuk menampung hasil rumus pythagoras
print("Menghitung sisi miring segitiga")
alas = float(input("Masukkan nilai alas: "))
tinggi = float(input("Masukka nilai tinggi: "))
hypo = (alas **2 + tinggi **2)** 0.5
print(hypo)

# 6 Mengkonversi tipe data 2: Membuat program menghitung sisi miring segitiga tanpa membuat variabel penampung
print("Menghitung sisi miring segitiga")
alas = float(input("Masukkan nilai alas: "))
tinggi = float(input("Masukka nilai tinggi: "))
print((alas **2 + tinggi **2)** 0.5)

# 7 Operator konkatensi
wowi = "pria solo"
wowo = "pria sawit"
print(wowi + " " + "Bestie" + " " + wowo)

# 8 Operator replikasi
wokwi = "hayang wowo rajin murojaah"
print(wokwi * 7)

# 9 Mengkonversi tipe data 3: konversi ke string
hbd = 1961
print("Takiya wokwi lahir pada tahun", str(hbd))
HBD = 1951
print("Rindawo lahir pada tahun", str(HBD))
habede = str(int(input("Ulang tahun mereka berjarak: ")))
print(type(habede))

# 10 Melihat  tipe data dari suatu variabel
mbg1 = "Malkist"
mbg2 = 3
mbg3 = 2.5
mbg4 = True
print(type(mbg1))
print(type(mbg2))
print(type(mbg3))
print(type(mbg4))

# 11 Kuis 7
variabel_a = int(input("Masukkan nilai a: "))
variabel_b = int(input("Masukkan nilai b: "))
print(variabel_a + variabel_b)
print(variabel_a - variabel_b)
print(variabel_a / variabel_b)
print(variabel_a * variabel_b)
print("Selamat anda sudah pintar matematika")

# 12 Kuis 8
x = float(input("Masukkan nilai x: "))
y = 1.0 / (x + 1.0 / (x + 1.0 / (x + 1.0 / x)))
print("hasil y adalah: ", y)

# 13 Kuis 9
jam = int(input("Waktu mulai jam: "))
menit = int(input("Waktu mulai menit: "))
durasi = int(input("Durasi acara menint: "))

menit_durasi = (menit + durasi)% 60
print(menit_durasi)
menit = menit_durasi

jam_durasi = (menit + durasi) // 60
print(jam_durasi)

jam += jam_durasi
jam % 24

print(jam, ".", menit, "WIB")
