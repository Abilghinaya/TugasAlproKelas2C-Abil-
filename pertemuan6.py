# 1	Perulangan dengan while, contoh 1
class Data: # Class oop
    def __init__(self, nim, password):
        self.__nim = nim
        self.__password = password
    
    @property # Get
    def nim(self):
        return self.__nim
    
    @property
    def password(self):
        return self.__password

user = Data(2007, "abibul")

print("\tSelamat datang di portal mahasiswa\n")
i = 3

while i > 0:
    NIM = int(input("Masukkan NIM: "))
    PW = input("Masukkan password: ")

    if (NIM == user.nim) and (PW == user.password):
        print("Selamat Login berhasil!")
        break

    else:
        i -= 1
        print("Maaf! NIM dan Password anda salah...")
        print(f"Kesempatan tersisa {i}")

        if i == 0:
            print(f"Kesempatan habis!")

# 2 perulangan dengan while 2
print("Pendataan bayi DS.Ngawi kulon")
data = 0

while data < 3:
    data += 1
    print(f"Telah lahir bayi {data}👶")

print("Walaweee banyaknyooo")

# 3 contoh kasus menghitung angka ganjil dan genap dengan while
print("Menghitung berapa angka genap dan ganjil muncul")
i = 0
genap = 0
ganjil = 0

angka = [13, 8, 7, 2, 55]

# Menampilkan isi list dulu
for x in angka:
    print(f"Angka {x}")

# Proses penghitungan
while i < len(angka):
    item = angka[i]
    
    if item % 2 == 0:
        genap += 1
    else:
        ganjil += 1
        
    i += 1 # Counter ditaruh paling bawah supaya semua index terbaca

print(f"Angka genap: {genap}")
print(f"Angka ganjil: {ganjil}")

# 4 kuis 15: implementasi while
class ErrorHarusAngka(Exception):
    pass

secret_number = 777

print(
    """
    🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️
    +==========================================+
    | Selamat datang di game saya, muggle!     |
    | Masukkan suatu angka dan tebak           |
    | angka berapa yang saya pilih             |
    | untuk kamu.                              |
    | Jadi, berapa angka rahasianya?           |
    +==========================================+
    🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️
    """
)

while True:
    try: # Program akan mencobanya disini, apabila error akan pindah ke exception
        bedekan = input("Masukkan angka dongss: ")
        
        if not bedekan.isdigit():
            # .isdigit() guna mengecek apakah input berupa murni angka
            raise ErrorHarusAngka (f"\'{bedekan}\' dongg!") # Pesan error dari sendiri (dibuat-buat)

    except ErrorHarusAngka as e: # Menampung apabila program error
        print("Harus angka yhaa baby sayanggggg!")
        print(f"Jangan seperti {e}")
        continue

    tebakan = int(bedekan) # Membuat variabel penampung dan membuat nilai bedekan menjadi int

    if tebakan == secret_number:
        print("Selamat, Muggle! Kamu bebas sekarang!")
        break
    else:
        print("Hahaha! Kamu nyangkut deh di Loop saya.")

# 5 perulangan dengan for contoh 1: bandingkan nilai a,b,c,d
data = {} # Penampung dictionary

# Membuat list dengan range dan memasukkannya ke dictionary
data["a"] = list(range(10)) # 0 sampai 9
for x in data["a"]:
    print(x)
print("\n")

data["b"] = list(range(2, 6)) # 2 sampai 5
for x in data["b"]:
    print(x)
print("\n")

data["c"] = list(range(4, 8, 4)) # Mulai 4, akhir 8, lompatan 4
for x in data["c"]:
    print(x)
print("\n")

# Perbaikan pada bagian "d" agar memanggil key yang benar
data["d"] = list(range(1, 5))
for x in data["d"]:
    print(x)
print("\n")

# 6 perulangan dengan for contoh 2: menghitung eksponensial 2
angka = 2
kuadrat = 1

# Melakukan perulangan dari 0 sampai 9
for x in range(0, 10):
    print(f"{angka}^{x} sama dengan: ", kuadrat)
    kuadrat *= 2 # Setiap putaran, nilainya dikali 2

# 7 contoh break dan continue
while True:
    nama = input("Masukkan nama (minimal 3 huruf, ketik 'exit' untuk keluar): ")

    if nama.lower() == "exit": # lower: mengubah teks jadi huruf kecil
        print("Menutup program...")
        break # Berhenti total
    
    if len(nama) < 3:
        print("Nama terlalu pendek! Coba lagi.")
        continue # Balik lagi ke atas untuk nanya input lagi
    
    print(f"Halo, {nama}! Selamat datang.")

# 8 kuis 16: implementasi break
class ErrorHarusAngka(Exception):
    pass

secret_number = 777

print(
    """
    🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️
    +==========================================+
    | Selamat datang di game saya, muggle!     |
    | Masukkan suatu angka dan tebak           |
    | angka berapa yang saya pilih             |
    | untuk kamu.                              |
    | Jadi, berapa angka rahasianya?           |
    +==========================================+
    🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️🧙‍♂️
    """
)

while True:
    try: # Program akan mencobanya disini, apabila error akan pindah ke exception
        bedekan = input("Masukkan angka dongss: ")
        
        if not bedekan.isdigit():
            # .isdigit() guna mengecek apakah input berupa murni angka
            raise ErrorHarusAngka (f"\'{bedekan}\' dongg!") # Pesan error dari sendiri (dibuat-buat)

    except ErrorHarusAngka as e: # Menampung apabila program error
        print("Harus angka yhaa baby sayanggggg!")
        print(f"Jangan seperti {e}")
        continue

    tebakan = int(bedekan) # Membuat variabel penampung dan membuat nilai bedekan menjadi int

    if tebakan == secret_number:
        print("Selamat, Muggle! Kamu bebas sekarang!")
        break
    else:
        print("Hahaha! Kamu nyangkut deh di Loop saya.")

# 9 kus 17: implementasi continue
nama = input("Masukkan nama: ")
nama = nama.upper()

n = 1  # Kita mulai dari angka 1

for x in nama:
    if x in "AIUEO":  # in: mengecek apakah input yang dimasukkan terdapat 'AIUEO' didalamnya
        continue # jika ada: maka huruf vokal akan diskip
    else:
        print(f"{n}. Huruf konsonan: {x}")
        n += 1  # Setiap kali cetak, angkanya naik

# 10 perulangan while dengan else
nyawa = 3
angka_rahasia = 7

while nyawa > 0: # berjalan selama true
    tebak = int(input("Tebak angka: "))
    if tebak == angka_rahasia:
        print("Hebat! Kamu menang.")
        break # Karena ada break, blok 'else' di bawah bakal di-skip!
    nyawa -= 1

else:
    # Ini cuma jalan kalau nyawa habis (loop selesai normal) atau istilahnya 'while' sudah false
    print("Game Over! Kamu cupu, nyawa habis.")

# 11 perulangan for dengan else
nama = input("Masukkan nama: ").upper()

for x in nama:
    print(f"Memproses huruf: {x}")
else:
    # Jalan karena semua huruf di input sudah diproses
    print("Semua huruf sudah selesai diperiksa!")

# 12 operasi logika python
a = 10
d = 10
b = a
c = 20

print(a is d) # is: mengecek 'apakah' keduanya objek yang sama dengan id nya
print(id(a))
print(id(d))
print(a != c)

# 13 operator logika vs. bit pada python
a = 5
b = 3
c = 2
d = 4

print((a > b)and(c < d))
print(a & b)
print(a & d)

# 14 binary shifting
a = 10  # Biner: 1010
print(a << 1) # Output: 20 (10100)
print(a >> 1) # Output: 5  (101)

# 15 Kuis 18: Latihan Bitwise operator dan Binary Shifting 
x = 4  # Biner: 100
y = 1  # Biner: 001

a = x & y     # Operasi bitwise AND (100 & 001 = 000) -> Hasil: 0
b = x | y     # Operasi bitwise OR (100 | 001 = 101) -> Hasil: 5
c = ~x        # Operasi bitwise NOT (Kebalikan bit) -> Hasil: -5
d = x ^ 5     # Operasi bitwise XOR (100 ^ 101 = 001) -> Hasil: 1
e = x >> 2    # Operasi shift kanan (100 geser 2 kali jadi 001) -> Hasil: 1
f = x << 2    # Operasi shift kiri (100 geser 2 kali jadi 10000) -> Hasil: 16

print(a, b, c, d, e, f)