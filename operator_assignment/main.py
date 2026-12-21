#operasi yang dapat dilakukan dengan penyingkatan
#operasi ditambah dengan assignment

print("\n=====PROGRAM OPERATOR ASSIGNMENT=====")
perhitungan = 5
bitwise = True
print("Angka perhitungannya: ", perhitungan)
print("Bitwise perhitungannya: ", bitwise)

a = int(input("\nMasukkan nilai pertama: "))
b = int(input("Masukkan nilai kedua: "))
c = input("Masukkan (True/False): ").lower() == "true"
d = int(input("Masukkan nilai untuk shift: "))
geser = int(input("Masukkan jumlah pergeseran bit: "))

nilai_awal_a = a
nilai_awal_b = b
nilai_awal_c = c
nilai_awal_d = d

#(+=)
print("\n==========(+=)==========")
a = nilai_awal_a
b = nilai_awal_b

a += perhitungan
b += perhitungan

print(nilai_awal_a, "+=", perhitungan, ":", a)
print(nilai_awal_b, "+=", perhitungan, ":", b)

#(-=)
print("\n==========(-=)==========")
a = nilai_awal_a
b = nilai_awal_b

a -= perhitungan
b -= perhitungan

print(nilai_awal_a, "-=", perhitungan, ":", a)
print(nilai_awal_b, "-=", perhitungan, ":", b)

#(*=)
print("\n==========(*=)==========")
a = nilai_awal_a
b = nilai_awal_b

a *= perhitungan
b *= perhitungan

print(nilai_awal_a, "*=", perhitungan, ":", a)
print(nilai_awal_b, "*=", perhitungan, ":", b)

#(/=)
print("\n==========(/=)==========")
a = nilai_awal_a
b = nilai_awal_b

a /= perhitungan
b /= perhitungan

print(nilai_awal_a, "/=", perhitungan, ":", a)
print(nilai_awal_b, "/=", perhitungan, ":", b)

#(%=)
print("\n==========(%=)==========")
a = nilai_awal_a
b = nilai_awal_b

a %= perhitungan
b %= perhitungan

print(nilai_awal_a, "%=", perhitungan, ":", a)
print(nilai_awal_b, "%=", perhitungan, ":", b)

#(//=)
print("\n==========(//=)==========")
a = nilai_awal_a
b = nilai_awal_b

a //= perhitungan
b //= perhitungan

print(nilai_awal_a, "//=", perhitungan, ":", a)
print(nilai_awal_b, "//=", perhitungan, ":", b)

#(**=)
print("\n==========(**=)==========")
a = nilai_awal_a
b = nilai_awal_b

a **= perhitungan
b **= perhitungan

print(nilai_awal_a, "**=", perhitungan, ":", a)
print(nilai_awal_b, "**=", perhitungan, ":", b)

#(|=)
print("\n==========(|=)==========")
c = nilai_awal_c
c |= bitwise

print(nilai_awal_c, "|=", bitwise, ":", c)

#(&=)
print("\n==========(&=)==========")
c = nilai_awal_c
c &= bitwise

print(nilai_awal_c, "&=", bitwise, ":", c)

#(^=)
print("\n==========(^=)==========")
c = nilai_awal_c
c ^= bitwise

print(nilai_awal_c, "^=", bitwise, ":", c)

#(<<=)
print("\n==========(<<=)==========")
d = nilai_awal_d
print("nilai awal:", d, ", binary", format(d, "08b"))

d <<= geser
print("nilai akhir:", d, ", binary", format(d, "08b"))

#(>>=)
print("\n==========(>>=)==========")
d = nilai_awal_d
print("nilai awal:", d, ", binary", format(d, "08b"))

d >>= geser
print("nilai akhir:", d, ", binary", format(d, "08b"))

