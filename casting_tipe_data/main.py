# casting adalah merubah dari satu tipe ke tipe lain
# tipe data: int, float, str, bool

## int
print("=============INTEGER=============")
data_int = 3
print("data: ", data_int, ", type: ", type(data_int))

data_float = float(data_int)
data_str = str(data_int)
data_bool = bool(data_int) #akan false jika nilai int = 0, selain itu true
print("data: ", data_float, ", type: ", type(data_float))
print("data: ", data_str, ", type: ", type(data_str))
print("data: ", data_bool, ", type: ", type(data_bool))

##float
print("=============FLOAT=============")
data_float = 9.9
print("data: ", data_float, ", type: ", type(data_float))

data_int = int(data_float) #akan dibulatkan kebawah(angka dibelakang komanya hilang/ga muncul)
data_str = str(data_float)
data_bool = bool(data_float) #akan false jika nilai float = 0, selain itu true
print("data: ", data_int, ", type: ", type(data_int))
print("data: ", data_str, ", type: ", type(data_str))
print("data: ", data_bool, ", type: ", type(data_bool))

##bool
print("=============BOOLEAN=============")
data_bool = True
print("data: ", data_bool, ", type: ", type(data_bool))

data_int = int(data_bool)
data_str = str(data_bool) 
data_float = float(data_bool) 
print("data: ", data_int, ", type: ", type(data_int))
print("data: ", data_str, ", type: ", type(data_str))
print("data: ", data_float, ", type: ", type(data_float))

##str
print("=============STRING=============")
data_str = "10"
print("data: ", data_str, ", type: ", type(data_str))

data_int = int(data_str) # nilai string harus angka
data_float = float(data_str) # nilai string harus angka
data_bool = bool(data_str) # akan false jika nilai stringnya kosong, jika string ada nilainya maka akan selalu true
print("data: ", data_int, ", type: ", type(data_int))
print("data: ", data_float, ", type: ", type(data_float))
print("data: ", data_bool, ", type: ", type(data_bool))

