import numpy as np

baris = int(input("Masukkan jumlah baris: "))
kolom = int(input("Masukkan jumlah kolom: "))

print("Masukkan elemen matriks A:")
a = []
for i in range(baris):
    row = list(map(int, input(f"Baris {i+1}: ").split()))
    a.append(row)

print("Masukkan elemen matriks B:")
b = []
for i in range(baris):
    row = list(map(int, input(f"Baris {i+1}: ").split()))
    b.append(row)

a = np.array(a)
b = np.array(b)

hasil1 = a-b
hasil2 = 3*a+b

print("\nHasil A - B:")
for baris_hasil in hasil1:
    print(baris_hasil.tolist())

print("\nHasil 3A + B:")
for baris_hasil in hasil2:
    print(baris_hasil.tolist())