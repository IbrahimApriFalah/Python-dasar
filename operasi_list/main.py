#count data
data_angka = [2,1,2,3,2,4,5,4,6,7,9,8,9,7,]
print(f"data angka: {data_angka}")

jumlah_data_2 = data_angka.count(2)
jumlah_data_7 = data_angka.count(7)

print(f"jumlah angka 2: {jumlah_data_2}")
print(f"jumlah angka 7: {jumlah_data_7}")

#ambil posisi data
data = ["Ibrahim", "Apri", "Falah", "Delmora", "Karya", "Keola"]
print(f"data: {data}")

index_falah = data.index("Falah")
index_keola = data.index("Keola")

print(f"index falah: {index_falah}")
print(f"index keola: {index_keola}")

#mengurutkan list
data_angka = [2,1,2,3,2,4,5,4,6,7,9,8,9,7,]
print(f"data angka sebelum disort: {data_angka}")

data_angka.sort()
print(f"data angka setelah disort: {data_angka}")

print(f"data sebelum disort: {data}")
data.sort()
print(f"data setelah disort: {data}")

#balik list
data_angka.reverse()
data.reverse()

print(f"data angka setelah direverse: {data_angka}")
print(f"data setelah direverse: {data}")