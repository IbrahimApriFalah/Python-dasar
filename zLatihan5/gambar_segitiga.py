##segitiga siku-siku

#menggunakan for
sisi = 10
count = 1

for i in range(sisi):
  print("*" * count)
  count += 1

print("\n")

#menggunakan while
sisi = 10
count = 1

while True:
  print("*" * count)
  count += 1

  if count > sisi:
    break

print("\n")

#hanya ganjil aja
sisi = 10
count = 1

while True:
  if count % 2:
    print("*" * count)
    count += 1
  else:
    count += 1
    continue

  if count > sisi:
    break

print("\n")

#hanya genap aja
sisi = 10
count = 1

while True:
  if count % 2:
    count += 1
    continue
      
  else:
    print("*" * count)
    count += 1

  if count > sisi:
    break

print("\n")

##segitiga sama kaki

#menggunakan for
sisi = 5

for i in range(1, sisi + 1):
  jumlah_spasi = sisi - i
  jumlah_count = (2 * i) - 1

  print(" " * jumlah_spasi + "*" * jumlah_count)

print("\n")

#menggunakan while
sisi = 5
i = 1

while i <= sisi:
  jumlah_spasi = sisi - i
  jumlah_count = (2 * i) - 1

  print(" " * jumlah_spasi + "*" * jumlah_count)
  i += 1

print("\n")

##segitiga sama kaki kebalik

#menggunakan for
sisi = 5

for i in range(1, sisi + 1):
  jumlah_spasi = i - 1
  jumlah_count = 2 * (sisi - i) + 1

  print(" " * jumlah_spasi + "*" * jumlah_count)

print("\n")

#menggunakan while
sisi = 5
i = 1

while i <= sisi:
  jumlah_spasi = i - 1
  jumlah_count = 2 * (sisi - i) + 1

  print(" " * jumlah_spasi + "*" * jumlah_count)
  i += 1

print("\n")

##segitiga siku-siku rata kana
#menggunakan for
sisi = 5

for i in range(1, sisi + 1):
  jumlah_spasi = sisi - i
  jumlah_count = i

  print(" " * jumlah_spasi + "*" * jumlah_count)

print("\n")

#menggunakan while
sisi = 5
i = 1

while i <= sisi:
  jumlah_spasi = sisi - i
  jumlah_count = i

  print(" " * jumlah_spasi + "*" * jumlah_count)
  i += 1

print("\n")

##segitiga sama kaki ke samping kanan
#menggunakan for
sisi = 5

for i in range(1, sisi + 1):
  print("*" * i)

for i in range(sisi - 1, 0, -1):
  print("*" * i)

print("\n")

#menggunakan while
sisi = 5
i = 1

while i <= sisi:
  print("*" * i)
  i += 1

i = sisi - 1

while i > 0:
  print("*" * i)
  i -= 1
  

print("\n")


##segitiga sama kaki ke samping kiri
#menggunakan for
sisi = 5

for i in range(1, sisi + 1):
  jumlah_spasi = sisi - i

  print(" " * jumlah_spasi + "*" * i)

for i in range(sisi - 1, 0, -1):
  jumlah_spasi = sisi - i

  print(" " * jumlah_spasi + "*" * i)

print("\n")

#menggunakan while
sisi = 5
i = 1

while i <= sisi:
  jumlah_spasi = sisi - i

  print(" " * jumlah_spasi + "*" * i)
  i += 1

i = sisi - 1

while i > 0:
  jumlah_spasi = sisi - i

  print(" " * jumlah_spasi + "*" * i)
  i -= 1

print("\n")