data_0 = [1, 2]
data_1 = [3, 4]

data_2d = [data_0, data_1]
data_2d_copy = data_2d.copy()

print(f"data 2d: {data_2d}")
print(f"data 2d copy: {data_2d_copy}")

#mengambil data
data = data_2d[0][1]
print(f"data: {data}")

# address semua list
print(f"address asli: {hex(id(data_2d))}")
print(f"address copy: {hex(id(data_2d_copy))}")

print("address dari member ke-1")
print(f"address asli: {hex(id(data_2d[0]))}")
print(f"address copy: {hex(id(data_2d_copy[0]))}")

data_2d[0][1] = 5
print(f"data 2d: {data_2d}")
print(f"data 2d copy: {data_2d_copy}")

#menggunakan deepcopy
from copy import deepcopy

data_2d = [data_0, data_1]
data_2d_deepcopy = deepcopy(data_2d)
print(f"data 2d deepcopy: {data_2d_deepcopy}")

print(f"address asli: {hex(id(data_2d))}")
print(f"address deepcopy: {hex(id(data_2d_deepcopy))}")

print("address dari member ke-1")
print(f"address asli: {hex(id(data_2d[0]))}")
print(f"address copy: {hex(id(data_2d_deepcopy[0]))}")

data_2d[0][1] = 10
print(f"data 2d: {data_2d}")
print(f"data 2d copy: {data_2d_copy}")
print(f"data 2d deepcopy: {data_2d_deepcopy}")