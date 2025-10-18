# contoh operator kondisi di Python

a = 10
b = 5
c = [1, 2, 3]

# perbandingan
print("== :", a == b)    # sama dengan
print("!= :", a != b)    # tidak sama
print(">  :", a > b)     # lebih besar
print("<  :", a < b)     # lebih kecil
print(">= :", a >= 10)   # lebih besar atau sama dengan
print("<= :", b <= 5)    # lebih kecil atau sama dengan

# operator logika
print("and :", a > 0 and b > 0)   # True jika kedua kondisi True
print("or  :", a < 0 or b > 0)    # True jika salah satu True
print("not :", not (a == b))      # negasi

# operator keanggotaan (membership)
print("in :", 2 in c)             # True jika 2 ada di list c
print("not in :", 4 not in c)     # True jika 4 tidak ada di list c

# operator identitas
x = c
y = [1, 2, 3]
print("is :", x is c)             # True karena x mengacu ke objek yang sama
print("is not :", x is not y)     # True karena y adalah objek berbeda

# chained comparison (lebih ringkas dan idiomatik)
n = 7
print("1 < n < 10 :", 1 < n < 10)

# expression kondisional (ternary)
hasil = "besar" if a > 100 else "kecil atau sedang"
print("hasil :", hasil)

# pengkondisian if / elif / else
if a > b:
    print("a lebih besar dari b")
elif a == b:
    print("a sama dengan b")
else:
    print("a lebih kecil dari b")