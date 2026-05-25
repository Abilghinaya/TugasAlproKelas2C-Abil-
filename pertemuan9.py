# 1. Bubble Sort
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

data = [64, 34, 25, 12, 22, 11, 90]
print(bubble_sort(data)) # [11, 12, 22, 25, 34, 64, 90]

# 2. Interactive Bubble Sort
my_list = []
swapped = True
num = int(input("Masukkan panjang elemen list yang akan diurutkan: "))

for i in range(num):
    val = float(input("Masukkan elemen list: "))
    my_list.append(val)

while swapped:
    swapped = False
    for i in range(len(my_list) - 1):
        if my_list[i] > my_list[i + 1]:
            swapped = True
            my_list[i], my_list[i + 1] = my_list[i + 1], my_list[i]

print("\nSorted")
print(my_list)

# 3. Method sort
my_list = [5,6,7,8,9]
my_list.sort()
print(my_list)

# 4. Method Reverse
my_list = [5,6,7,8,9]
my_list.reverse()
print(my_list)

# 5. The inner life of list - 1
list_1 = [1]
list_2 = list_1
list_1[0] = 2
print(list_2)

# 6. Slice - 1: [awal:akhir]
my_list = [5,6,7,8,9]
new_list = my_list[1:3]
print(new_list)

# 7. Slice - 2: [positif:negative]
my_list = [5,6,7,8,9]
new_list = my_list[1:-1]
print(new_list)

# 8.Slice - 3: [negative:positif]
my_list = [5,6,7,8,9]
new_list = my_list[-1:1]
print(new_list)

# 9. Slice - 4: [:akhir]
my_list = [5,6,7,8,9]
new_list = my_list[:2]
print(new_list)

# 10. Slice - 5: [awal:]
my_list = [5,6,7,8,9]
new_list = my_list[2:]
print(new_list)

# 11. Slice - 6: [:]
my_list = [5,6,7,8,9]
new_list = my_list[:]
print(new_list)

# 12. Menghapus slice
my_list = [5,6,7,8,9]
del my_list[1:3]
print(my_list)

# 13. Menghapus semua elemen list
my_list = [5,6,7,8,9]
del my_list[:]
print(my_list)

# 14. Menghapus list
my_list = [5,6,7,8,9]
del my_list
print(my_list)

# 15. Penggunaan operator in
my_list = [11, 12, 13, 14, 15]

print(5 in my_list)

# 16. Penggunaan operator not in
my_list = [11, 12, 13, 14, 15]

print(5 not in my_list)

# 17. Simple program dari list – 1
my_list = [11, 15, 21, 3, 7, 22, 17]
largest = my_list[0]

for i in range(1, len(my_list)):
    if my_list[i] > largest:
        largest = my_list[i]

print(largest)

# 18. Simple program dari list – 2
my_list = [11, 15, 21, 3, 7, 22, 17]
largest = my_list[0]

for i in my_list:
    if i > largest:
        largest = i

print(largest)

# 19. Simple program dari list – 3
my_list = [11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
to_find = 15
found = False

for i in range(len(my_list)):
    found = my_list[i] == to_find
    if found:
        break

if found:
    print("Elemen ditemukan pada index ke-", i)
else:
    print("Tidak ada di dalam list")

# 20. Kuis 21
tebakan = [3, 7, 11, 42, 34, 49]
hasil   = [5, 9, 11, 42, 3, 49]

benar = 0
angka_benar = []

for angka in tebakan:
    if angka in hasil:
        benar += 1
        angka_benar.append(angka)

print(f"Angka yang benar: {angka_benar}")
print(f"Jumlah tebakan benar: {benar}")

# 21. kuis 22
my_list = [1, 2, 4, 4, 1, 4, 2, 6, 2, 9]
temp = []

for angka in my_list:
    if angka not in temp:
        temp.append(angka)

print(f"List awal : {my_list}")
print(f"List unik : {temp}")