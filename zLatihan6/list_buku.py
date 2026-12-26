#program list buku

list_buku = []

while True:
  print("\n" + 15 * "=" + "PROGRAM LIST" + 15 * "=")
  print("Masukkan data buku")
  judul = input("Judul\t\t: ")
  penulis = input("Nama penulis\t: ")

  data_buku = [[judul], [penulis]]
  list_buku.append(data_buku)
  print("\n")
  print(list_buku)
  print("\n")

  print(43 * "-")
  print("No.\t | Judul\t | Penulis\t")
  for index, buku in enumerate(list_buku):
    print(f"{index + 1}\t | {buku[0]}\t | {buku[1]}\t")

  print(43 * "-")

  isLanjut = input("Apakah ingin dilanjutkan (y/n)?  ")

  if isLanjut == "n":
    break

print(43 * "=")