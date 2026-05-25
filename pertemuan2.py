# 1 Literal pada Python: Buatlah 2 print() yang berisi literal string dan integer
print("2", type("2"))
print(2, type(2))

# 2 Integer: Buatlah fungsi print() yang berisi literal integer sebelas juta seratus sebelas ribu seratus sebelas.  Buatlah juga dalam bentuk positif dan negatif.
print(11_111_111)
print(11111111)

print(-11_111_111)
print(-11111111)

# 3 Additional Convention: Buatlah fungsi print() yang berisi literal untuk representasi nilai bilangan octal dan hexadecimal
print(0o12)
print(oct(10))

print(0x1A)
print(hex(26))

# 4 Float: Buatlah fungsi print() yang berisi literal float 0.4 dan 4.0; buat juga bentuk lainnya tanpa memasukkan angka 0; Buat juga dengan nilai float menggunakan nilai eksponensial.
print(0.4, type(0.4))
print(4.0, type(4.0))

print(.2, type(.2))
print(2., type(2.))

print(1.2e3, type(1.2e3))
print(12e-4, type(12e-4))

# 5 String: Buatlah fungsi print() yang berisi literal string dengan petik 2 (“ “) dan petik satu (‘ ‘)
print("2", type("2"))
print('2', type('2'))

# 6 Boolean Values: Buatlah fungsi print yang berisi literal Bolean 
print(True, type(True))
print(False, type(False))

print(bool(1), type(bool(1)))
print(bool(-1), type(bool(-1)))
print(bool(0), type(bool(0)))

# 7 Operator Pangkat: Buatlah 4 print yang berisi operasi pemangkatan 2 buah literal: integer-integer, integer-float, float-integer, float-float
print(3**2)
print(3**2.5)
print(3.2**2)
print(2.2**2.5)

# 8 Operator Perkalian: Buatlah 4 print yang berisi operasi perkalian 2 buah literal: integer-integer, integer-float, float-integer, float-float
print(4*5)
print(3*5.2)
print(3.5*2)
print(2.2*6.5)

# 9 Operator Pembagian: Buatlah 4 print yang berisi operasi pembagian 2 buah literal: integer-integer, integer-float, float-integer, float-float
print(6/2)
print(3/1.5)
print(3.6/2)
print(5.2/1.5)

# 10 Operator pembagian integer: Buatlah 4 print yang berisi operasi pembagian integer 2 buah literal: integer-integer, integer-float, float-integer, float-float
print(8//2)
print(4//1.5)
print(6.5//2)
print(10.2//1.5)

# 11 Operator Modulo: Buatlah 4 print yang berisi operasi modulo 2 buah literal: integer-integer, integer-float, float-integer, float-float
print(9%2)
print(5%1.5)
print(6.5%3)
print(10.5%3.5)

# 12 Operator Unary dan Binary
x = 10
print(+x)
print(-x)
print(bool(not x))

y = 5
print(x+y)
print(x==y)
print(bool(x) and bool(y))

# 13 Subekspresi
print(((2+7)*5)/(4-2))

# 14 Kuis
print((2**4), (2*4), (2*4))
print((-2/4), (2/4), (2//4), (-2//4))
print((2%-4), (2%4), (2**3**2))
