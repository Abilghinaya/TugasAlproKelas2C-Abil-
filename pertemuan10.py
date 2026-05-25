""" 1. List comprehension
warna = ["ngawi", "bekasi"]
objek = ["arak", "tuak"]

kombinasi = [[w, o] for w in warna for o in objek]
print(kombinasi)
"""
""" 2. Arrat 2 dimensi
matriks = [[j for j in range(3)] for i in range(3)]
print(matriks)
"""

""" 3. List Multidimensi
lantai = 2
baris = 2
kolom = 2

sekolah = [[[f"{l}{b}{k}" for k in range(kolom)] for b in range(baris)] for l in range(lantai)]
print(sekolah)
"""

""" 4. Fungsi Berparameter
def hitung(nomer):
    hasil = nomer * 5
    print(f"hasilnya: {hasil}")

hitung(6)
"""

""" 5. Kuis 1
hasil = [a*3 for a in range(1,11) if a % 2 == 0]
print(hasil)
"""

"""6. Kuis 2
hasil = [[(y*3)+x for x in range(1, 4)]for y in range(3)]
print(hasil)
"""

""" 7. Kuis 3
data = [
    [2,4],
    [6,8],
    [10,12]
]
hasil = [y for x in data for y in x]
print(hasil)
"""

""" 8. Kuis 4
def luas(panjang, lebar):
    hasil = panjang * lebar
    print(f"hasilnya: {hasil}")

luas(8,5)
"""