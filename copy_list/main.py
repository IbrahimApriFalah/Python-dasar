##teknik menduplikat list

#pass by reference
data_1 = ["Ibrahim", "Apri", "Falah"]
print(f"data 1: {data_1}")

data_2 = data_1 #pass by reference
print(f"data 2: {data_2}")

#merubah kedua list
data_1[1] = "Raisya"
data_2.sort()

print(f"data 1: {data_1}")
print(f"data 2: {data_2}")

#menduplikat list dengan copy
print("membuat list ketiga dengan data_1.copy()")
data_3 = data_1.copy() #full duplikat
print(f"data 3: {data_3}")

#merubah index ke-2 dari data 3
print(f"ubah index ke-2 dari data 3")
data_3[2] = "Delmora"

print(f"data 1: {data_1}")
print(f"data 2: {data_2}")
print(f"data 3: {data_3}")

#address dari semua list
print(f"address data 1: {hex(id(data_1))}")
print(f"address data 2: {hex(id(data_2))}")
print(f"address data 3: {hex(id(data_3))}")
