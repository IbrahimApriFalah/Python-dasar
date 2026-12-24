##diamond
#menggunakan for
sisi = 5

for i in range(1, sisi + 1):
  jumlah_spasi = sisi - i
  jumlah_count = (2 * i) - 1

  print(" " * jumlah_spasi + "*" * jumlah_count)

for i in range(1, sisi + 1):
  jumlah_spasi = i - 1
  jumlah_count = 2 * (sisi - i) + 1
    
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

i = 1

while i <= sisi:
  jumlah_spasi = i - 1
  jumlah_count = 2 * (sisi - i) + 1

  print(" " * jumlah_spasi + "*" * jumlah_count)
  i += 1

print("\n")