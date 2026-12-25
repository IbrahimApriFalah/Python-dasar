data_list_biasa = [1, 2, 3, 4]
print(f"list biasa: {data_list_biasa}")

data_0 = [1, 2]
data_1 = [3, 4]

list_2d = [data_0, data_1]
print(f"list 2d: {list_2d}")

#contoh
print("\n")
peserta_0 = ["Ibrahim", 18, "Laki-laki"]
peserta_1 = ["Raisya", 19, "Perempuan"]
peserta_2 = ["Mora", 20, "Laki-laki"]

list_peserta = [peserta_0, peserta_1, peserta_2]
print(f"Peserta: {list_peserta}")

for peserta in list_peserta:
  print(f"Nama\t\t: {peserta[0]}")
  print(f"Usia\t\t: {peserta[1]}")
  print(f"Jenis kelamin\t: {peserta[2]}\n")

# ada permasalahan dengan reference
list_copy = list_peserta.copy()
print(f"Peserta: {list_copy}")

peserta_0[0] = "Baim" 
print(f"Peserta: {list_copy}")
print(f"Peserta: {list_peserta}")

print(f"address: {hex(id(list_copy))}")
print(f"address: {hex(id(list_peserta))}")