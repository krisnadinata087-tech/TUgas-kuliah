# Latihan 2.1. Operator
# Program ini mengimplementasikan rumus persamaan kuadrat ax² + bx + c = 0
# Menghitung akar-akar persamaan menggunakan operator aritmatika
# Input dari user: koefisien a, b, c

import math  # Digunakan untuk fungsi sqrt (akar kuadrat)

# Input koefisien a, b, c dari user
print("Solvers Persamaan Kuadrat ax² + bx + c = 0")
a = float(input("Masukkan nilai a: "))
b = float(input("Masukkan nilai b: "))
c = float(input("Masukkan nilai c: "))

# Perhitungan diskriminan menggunakan operator aritmatika
# Diskriminan D = b² - 4ac
D = b**2 - 4*a*c  # ** untuk pangkat 2, - untuk pengurangan, * untuk perkalian

print(f"\nDiskriminan (D = b² - 4ac) = {D}")

# Menentukan jumlah akar berdasarkan diskriminan menggunakan operator perbandingan
if D > 0:  # D > 0: dua akar real berbeda
    # Menghitung akar pertama: x1 = (-b + sqrt(D)) / (2a)
    x1 = (-b + math.sqrt(D)) / (2 * a)
    # Menghitung akar kedua: x2 = (-b - sqrt(D)) / (2a)
    x2 = (-b - math.sqrt(D)) / (2 * a)
    print(f"Akar pertama (x1) = {x1}")
    print(f"Akar kedua (x2) = {x2}")
elif D == 0:  # D == 0: satu akar real (akar ganda)
    # Akar tunggal: x = -b / (2a)
    x = -b / (2 * a)
    print(f"Akar tunggal (x) = {x}")
else:  # D < 0: dua akar imajiner
    # Bagian real: -b / (2a)
    real = -b / (2 * a)
    # Bagian imajiner: sqrt(-D) / (2a)
    imag = math.sqrt(-D) / (2 * a)
    print(f"Akar pertama: {real} + {imag}i")
    print(f"Akar kedua: {real} - {imag}i")

