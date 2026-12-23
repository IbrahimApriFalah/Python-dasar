#pass -> berfungsi sebagai dummy, tidak akan dieksekusi
print(15 * "=" + "PASS" + 15 * "=")

angka = 0
print(f"angka sekarang {angka}\n")

while angka < 5:
  angka += 1
  if angka == 3:
    pass #ini tidak akan dieksekusi
  print(f"angka ke-{angka}")

print("\nselesai")
print(34 * "=" + "\n")

#continue -> berfungsi untuk membuat loop meloncat ke step selanjutnya
print(13 * "=" + "CONTINUE" + 13 * "=")

angka = 0
print(f"angka sekarang {angka}")

while angka < 5:
  angka += 1
  print(f"\nloop ke-{angka}")

  if angka == 3:
    print("ini continue")
    continue
  print(f"angka ke-{angka}")
  print("ulang lagi")

print("\nselesai")
print(35 * "=" + "\n")

#break -> berfungsi untuk menghentikan seluruh perulangan
print(15 * "=" + "BREAK" + 15 * "=")

angka = 0
print(f"angka sekarang {angka}")

while angka < 5:
  angka += 1
  print(f"\nloop ke-{angka}")

  if angka == 3:
    print("ini break")
    break
  print(f"angka ke-{angka}")
  print("ulang lagi")

print("\nselesai")
print(35 * "=" + "\n")

#contoh
print(15 * "=" + "CONTOH" + 15 * "=")

data_int = int(input("Hitung sampai: "))

angka = 0

while True:
  angka += 1
  print(f"Count: {angka}")

  if angka == data_int:
    print("Selesai berhitung")
    break

print(35 * "=" + "\n")