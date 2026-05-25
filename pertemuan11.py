# ==============================================================================
#                          KUMPULAN KODE MATERI PRAKTIKUM
# ==============================================================================

# ==============================================================================
# MATERI: PERTEMUAN 11 (Returning a result from a function)
# ==============================================================================

# No 1 Return tanpa ekspresi: memanggil fungsi tanpa argumen
def selamat_ulang_tahun(harapan = True): #harapan jika True maka akan menampilkan selamat ulang tahun
    print("tiga....")
    print("dua.....")
    print("satu....")
    if not harapan: # jika harapan bernilai False
        return # akan menghentikan fungsi
    print("selamat ulang tahun")
     
selamat_ulang_tahun()


# No 2 Return tanpa ekspresi: memanggil fungsi dengan argumen False
def selamat_ulang_tahun(harapan = True): #harapan jika True maka akan menampilkan selamat ulang tahun
    print("tiga....")
    print("dua.....")
    print("satu....")
    if not harapan: # jika harapan bernilai False
        return # akan menghentikan fungsi
    print("selamat ulang tahun")
     
selamat_ulang_tahun(False)


# No 3 Return dengan ekspresi: menyimpan nilai yang di return ke dalam variabel
def fungsi():
    return 1 + 2

x = fungsi()
print("hasil dari fungsi adalah", x)


# No 4 Return dengan ekspresi: mengabaikan nilai yang di return dari fungsi
def kosong():
    print("kosong")
    return 123

print("hasil:")
kosong()
print("karena diabaikan, maka tidak ada nilai yang di return dari fungsi")


# No 5 Keyword None
def fungsi_angka_genap(n): # keyword none merupakan untuk mengembalikan nilai None
    if(n % 2 == 0): # jika n dibagi 2 sisa 0 maka angka true
        return True # jika n dibagi 2 sisa 1 maka angka none

print(fungsi_angka_genap(10))
print(fungsi_angka_genap(9))


# No 6 List sebagai argument dari fungsi
def jumlah_kosong(list):
    jumlah = 0
    for angka in list:
        jumlah += angka  
    return jumlah

print(jumlah_kosong([10, 12, 13]))


# No 7 Coba ganti argument pada saat pemanggilan sesuai dengan modul
def jumlah_kosong(list):
    jumlah = 0
    for angka in list:
        jumlah += angka  
    return jumlah

# Catatan: Diuji menggunakan blok try-except karena pemanggilan ini menghasilkan error sesuai modul
try:
    print(jumlah_kosong(10))
except TypeError as e:
    print("Terjadi TypeError sesuai modul:", e)


# No 8 List sebagai hasil dari fungsi
def fungsi_list(n): 
    list_a = []
    for i in range(0,n):
        list_a.insert(0, i)
    return list_a

print(fungsi_list(5))


# No 9 Kuis 23
def tahun_kabisat(tahun):
# jika tahun dibagi 4 sisa 0 dan dibagi 100 sisa bukan 0 atau dibagi 400 sisa 0 agar tahun kabisat
    if (tahun % 4 == 0 and tahun % 100 != 0) or (tahun % 400 == 0):
        return True # hasil memenuhi syarat
    else:
        return False # hasil tidak memenuhi syarat

data_uji = [1900, 2000, 2016, 1987]
data_hasil = [False, True, True, False]

for i in range(len(data_uji)): # len untuk menghitung panjang data
    th = data_uji[i] # menyimpan data_uji ke th
    print(th, "-> ", end="")
    hasil = tahun_kabisat(th) # memanggil fungsi
    if hasil == data_hasil[i]: # membandingkan hasil
        print("Ok")
    else:
        print("Gagal")


# No 10 Kuis 24
def tahun_kabisat(tahun):
# jika tahun dibagi 4 sisa 0 dan dibagi 100 sisa bukan 0 atau dibagi 400 sisa 0 agar tahun kabisat
    if (tahun % 4 == 0 and tahun % 100 != 0) or (tahun % 400 == 0):
        return True # hasil memenuhi syarat
    else:
        return False # hasil tidak memenuhi syarat
    
def hari_didalam_bulan(tahun, bulan):
    hari_per_bulan = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if bulan == 2 and tahun_kabisat(tahun):
        return 29
    return hari_per_bulan[bulan]

data_uji = [1900, 2000, 2016, 1987]
data_bulan = [2, 2, 1, 11]
data_hasil = [28, 29, 31, 30]

for i in range(len(data_uji)): # len untuk menghitung panjang data
    thn = data_uji[i] # menyimpan data_uji ke thn
    bln = data_bulan[i] # menyimpan data_bulan ke bln
    print(thn, bln, "-> ", end="")
    hasil = hari_didalam_bulan(thn, bln) # memanggil fungsi

    if hasil == data_hasil[i]: # membandingkan hasil
        print("Ok")
    else:
        print("Gagal")


# No 11 Kuis 25
def tahun_kabisat(tahun):
# jika tahun dibagi 4 sisa 0 dan dibagi 100 sisa bukan 0 atau dibagi 400 sisa 0 agar tahun kabisat
    if (tahun % 4 == 0 and tahun % 100 != 0) or (tahun % 400 == 0):
        return True # hasil memenuhi syarat
    else:
        return False # hasil tidak memenuhi syarat
    
def hari_didalam_bulan(tahun, bulan):
    hari_per_bulan = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if bulan == 2 and tahun_kabisat(tahun):
        return 29
    return hari_per_bulan[bulan]

def hari_pada_tahun(tahun, bulan, hari):
    total_hari = 0
    for i in range(1, bulan):
        total_hari += hari_didalam_bulan(tahun, i)
    return total_hari + hari

print(hari_pada_tahun(2000, 12, 31))


# No 12 Kuis 26
def cek_prima(bilangan):
    if bilangan <= 1:
        return False
    for i in range(2, bilangan):
        if bilangan % i == 0:
            return False
    return True

for i in range(1, 20):
    if cek_prima(i + 1):
        print(i + 1, end=" ")
print()


# No 13 Kuis 27
def cek_prima(bilangan):
    if bilangan <= 1:
        return False
    for i in range(2, bilangan):
        if bilangan % i == 0:
            return False
    return True

for i in range(1, 20):
    if cek_prima(i + 1):
        print(i + 1, end=" ")
print()


# No 14 Kuis 28
# 1 mil = 1.609344 km, 1 galon = 3.785411784 liter
def Liter100km_ke_mpg(liter): # menghitung liter per 100 km ke mil per galon
    mill = 100 / 1.609344
    galon = liter / 3.785411784
    return mill / galon

def mpg_ke_Liter100km(mil): # menghitung mil per galon ke liter per 100 km
    liter = 3.785411784
    km100 = (mil * 1.609344) / 100
    return liter / km100

print(Liter100km_ke_mpg(3.9))
print(Liter100km_ke_mpg(7.5))
print(Liter100km_ke_mpg(10.))
print(mpg_ke_Liter100km(60.3))
print(mpg_ke_Liter100km(31.4))
print(mpg_ke_Liter100km(23.5))

