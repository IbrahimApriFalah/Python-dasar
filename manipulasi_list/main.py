##operasi
#index     0(-3)    1(-2)    2(-1) 
data = ["Ibrahim", "Apri", "Falah"]

#mengambil data dari list
data_0 = data[0]
print(f"data pertama (index 0): {data_0}")

data_terakhir = data[-1]
print(f"data terakhir: {data_0}")

data_apri = data[1]
print(f"data apri: {data_apri}")

#mengambil info jumlah data dalam list
panjang_data = len(data)
print(f"panjang data: {panjang_data}")

##manipulasi data list
#menambahkan item pada list sesuai posisi
print(f"data sebelum ditambah: {data}")

data.insert(1, "Baim") #.insert(posisi, item)
print(f"data setelah ditambah: {data}")

#menambah di akhir list
data.append("delmora") #.append(item)
print(f"data ditambah lagi diakhir: {data}")

#menambahkan list dengan list
data_baru = ["delmora", "karya", "keola"]
data.extend(data_baru)

print(f"data gabungan: {data}")

#merubah data
data[4] = "sultan"
print(f"data setelah diubah: {data}")

#meremove data
data.remove("Ibrahim")
print(f"data setelah dihapus: {data}")

#menghapus data berdasarkan index
del data[0:3]
print(f"data setelah dihapus dari index ke-0 sampai index ke-3: {data}")

#meremove data paling belakang
data_akhir = data.pop()
print(f"data setelah dihapus yang paling akhir: {data}")
print(f"data akhir yang dihapus: {data_akhir}")

#menghapus seluruh isi list
data.clear()
print(f"data setelah dihapus semua: {data}")