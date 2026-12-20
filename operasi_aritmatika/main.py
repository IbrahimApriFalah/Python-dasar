# operasi aritmatika

angka1 = int(input("Masukkan angka pertama: "))
angka2 = int(input("Masukkan angka kedua: "))

# operasi penjumlahan (+)
hasil = angka1 + angka2
print(angka1, "+", angka2, "=", hasil)

# operasi pengurangan (-)
hasil = angka1 - angka2
print(angka1, "-", angka2, "=", hasil)

# operasi perkalian (*)
hasil = angka1 * angka2
print(angka1, "*", angka2, "=", hasil)

# operasi pembagian (/)
hasil = angka1 / angka2
print(angka1, "/", angka2, "=", hasil)

# operasi eksponen (**)
hasil = angka1**angka2
print(angka1, "**", angka2, "=", hasil)

# operasi modulus (%)
hasil = angka1 % angka2
print(angka1, "%", angka2, "=", hasil)

# operasi floor division (//)
hasil = angka1 // angka2
print(angka1, "//", angka2, "=", hasil)

# prioritas operasi 
'''
1. tanda kurung()
2. eksponen
3. perkalian/pembagian/floor division/modulus
4. penjumlahan/pengurangan)
'''

x = int(input("Masukkan angka pertama: "))
y = int(input("Masukkan angka kedua: "))
z = int(input("Masukkan angka ketiga: "))

hasil = x**y * (z + x) / y - y % z // x
print(f"{x} ** {y} * ({z} + {x}) / {y} - {y} % {z} // {x} = {hasil}")

hasil = (x + y) * z
print('(', x, '+', y, ')', '*', z, '=', hasil)