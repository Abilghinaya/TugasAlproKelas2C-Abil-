
# ==============================================================================
# MATERI: PERTEMUAN 12 (Scope dan Multi-parameter function in python)
# ==============================================================================

# No 1 Variable local: variable yang berada di dalam fungsi
def penjumlahan(x):
    bilangan = 7
    return x + 7
print(penjumlahan(4)) #output: 11


# No 2 Variable di luar fungsi -1
bilangan = 2
def penjumlahan(x):
    return x + bilangan
print(penjumlahan(7)) #output: 9


# No 3 Variable di luar fungsi -2
def perkalian(x):
    return x * bilangan
bilangan = 5
print(perkalian(3)) #output: 15


# No 4 Variable global dengan keyword ‘global’
bilangan = 2
print(bilangan) #output: 2
def return_bilangan():
    global bilangan
    bilangan = 5
    return bilangan
print(return_bilangan()) #output: 5
print(bilangan) #output: 5


# No 5 Kuis IMT
def hitung_imt(berat, tinggi):
    imt = float(berat) / (float(tinggi) * float(tinggi))
    return imt

# Menggunakan simulasi variabel agar skrip langsung berjalan tanpa hambatan input()
berat = 65.0
tinggi = 1.70

index_masa_tubuh = hitung_imt(berat, tinggi)
kategori = ["Normal", "Gemuk", "Obesitas"]

if index_masa_tubuh >= 18.5 and index_masa_tubuh < 25:
    print("Index Masa Tubuh anda adalah:", index_masa_tubuh, "Termasuk kategori:", kategori[0])
elif index_masa_tubuh >= 25 and index_masa_tubuh < 27:
    print("Index Masa Tubuh anda adalah:", index_masa_tubuh, "Termasuk kategori:", kategori[1])
else:
    print("Index Masa Tubuh anda adalah:", index_masa_tubuh, "Termasuk kategori:", kategori[2])


# No 6 Fungsi segitiga -1
def cek_segitiga(a,b,c):
    if a + b <= c:
        return False
    if b + c <= a:
        return False
    if a + c <= b:
        return False
    return True
print(cek_segitiga(1,1,1))
print(cek_segitiga(1,1,3))


# No 7 Fungsi segitiga -2
def cek_segitiga(a,b,c):
    if a + b <= c or b + c <= a or a + c <= b:
        return False
    return True
print(cek_segitiga(1,1,1))
print(cek_segitiga(1,1,3))


# No 8 Fungsi segitiga -3
def cek_segitiga(a,b,c):
    return a + b > c and b + c > a and a + c > b
print(cek_segitiga(1,1,1))
print(cek_segitiga(1,1,3))


# No 9 Kuis Faktorial
def faktorial(n):
    if n < 0:
        return None
    if n < 2:
        return 1
 
    hasil = 1 
    for i in range(2, n + 1): 
        hasil *= i 
    return hasil
print("5! =", faktorial(5))


# No 10 Kuis Fibonacci
def fibonacci(n):
    if n < 1:
        return None
    if n < 3:
        return 1
    
    elem_1 = elem_2 = 1 
    hasil_jumlah = 0 
    for i in range(3, n + 1): 
        hasil_jumlah = elem_1 + elem_2 
        elem_1, elem_2 = elem_2, hasil_jumlah 
    return elem_2 

for n in range(1, 10):
    print(n, "->", fibonacci(n))


# No 11 Rekursif faktorial
def faktorial_rekursif(n):
    if n < 0:
        return None
    if n < 2:
        return 1
    return n * faktorial_rekursif(n-1)

print("5! (Rekursif) =", faktorial_rekursif(5))


# No 12 Rekursif Fibonacci
def fibonacci_rekursif(n):
    if n < 1:
        return None
    if n < 3:
        return 1
    return fibonacci_rekursif(n - 1) + fibonacci_rekursif(n - 2)

for n in range(1, 10):
    print(n, "->", fibonacci_rekursif(n))