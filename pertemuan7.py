# 1. Indexing List
mewing = ["juling", "tsunami", "kuda", "olahraga"]

if "juling" in mewing: # Pengecekan "Apakah barang tersebut berada didalam list tidak"
    mewing.insert(1, "tonggos") # Penambahan isi list "Yang bisa mengatur index ke"
    print(f"Isi list: {mewing}")

    for x in mewing: # Pencetakan ulang satu-satu
        print(f"Pencetakan ulang: {x}")

# 2. Mengakses Isi List
import random

print("==List anak Aceh yang ganteng==")
aceh = ["Rahul", "Bang jak", "Bambang", "Surip"]

acak = random.choice(aceh)
# Fungsi acak pada module 'random' yang dimana ia khusus untuk deretan se[parator]
print(f"Orang aceh yang ganteng hari ini: {acak}")

# Print dengan slicing 'memotong' [start: end: step]
tampung = aceh[0:2] # Menge-print hanya dari 'Rahul' sampai 'Bambang'
print(f"==Tampung untuk slicing==")
print(f"{tampung}")

# 3. Fungsi len()
fungsi = int(input("Batas maksimal list: ")) # Contoh input: 6
liss = ["tayo", "lany", "gani", "rogi"] # Panjangnya 4

if len(liss) < fungsi: # "Selama isi list masih kurang dari batas"
    sayang = input("Nama tambahan: ")
    liss.append(sayang)
    print(f"Berhasil ditambah! Isi list sekarang: {liss}")
else:
    print(f"Gagal! List sudah mencapai batas {fungsi} orang.")

# 4. Menghapus elemen dari list
print(f"==Penghapusan isi list==")
anjay = ["huhu", "haha", "hehe", "hehe", "hoho"]
print(f"Nilai sebelum dihapus: {anjay}")

del anjay[1] # Penghapusan berdasar index
anjay.remove("hoho") # Penghapusan dengan "nama barang nya"

print(f"Setelah di hapus: {anjay}")

# 5. Negative index
haha = [1, 2, 3, 4, 5, 6]
print(f"Isi list: {haha}")

tampung = haha[-6:-1] # Menghitung index dari -6 yang berarti dari paling kiri...
print(f"Mencetak dengan index minus: {tampung}")

# 6. Kuis 19
topi_list = [1, 2, 3, 4, 5]

topi_list[2] = int(input("Masukkan angka : "))
# Mengubah angka tengah (index ke-2) dengan input dari user

del topi_list[-1]
# Menghapus elemen terakhir dari list

print(len(topi_list))
# Menampilkan panjang list

print(topi_list)
# Menampilkan isi list

# 7. Contoh 1 append() dan insert()
hahay = ["epep", "ml", "pubg", "pees"]
hahay.append("Bis simulator") # menambahkan isi list
hahay.insert(3, "hok") # menyelipkan isi list berdasarkan index
print(f"Isi list sekarang: {hahay}")

# 8. Contoh 2
liss = []

for i, x in enumerate(range(1, 10), start=1):
    # mengurutkan dengan fungsi enumerate dengan 'start=1'
    # Mengambil panjang dari 1-10
    total = x * 7
    liss.append(total)
    # Menampung nya menjadi list dengan menambahkannya
    print(f"Isi list {i}: {liss}")

# 9. Contoh 2
liss = []

for i in range(1, 10, 2):
    liss.insert(0, i-1)

print(liss)

# 10. dan 11. menggunakan list
liss = []

for i, x in enumerate(range(1, 10, 2)):
    liss.append(x)
    print(f"{i} dengan: {x}")

print(liss)

# 12. List in action 2: cobalah yang ada variable my_list, serta yang menggunakan for
# list in action 2
my_list = [1, 2, 3, 4, 5]

for i in range(len(my_list)):
    my_list[i] = my_list[i] * 2

print(my_list)

# 13. Kuis 20
# Langkah 1: buat list kosong
exo = []
print("langkah 1:", exo)

# Langkah 2: tambahkan anggota satu per satu
exo.append("Suho")
exo.append("Kai")
exo.append("Chanyeol")
exo.append("Sehun")
print("langkah 2:", exo)

# Langkah 3: tambahkan beberapa anggota sekaligus dengan perulangan
for i in ["DO", "Baekhyun", "Kris", "Lay", "Luhan", "Tao", "Chen"]:
    exo.append(i)
print("langkah 3:", exo)

# Langkah 4: hapus beberapa anggota
exo.remove("Kris")
exo.remove("Luhan")
exo.remove("Tao")
print("langkah 4:", exo)

# Langkah 5: sisipkan anggota di posisi tertentu
exo.insert(3, "Xiumin")
print("langkah 5:", exo)