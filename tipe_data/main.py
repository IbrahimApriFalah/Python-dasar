# tipe data angka satuan yang ga ada komanya (integer)
data_integer = 123

print("data: ", data_integer,) 
print("bertipe: ", type(data_integer))

# tipe data decimal (float)
data_float = 7.7

print("data: ", data_float)
print("bertipe: ", type(data_float))

# tipe data kumpulan karakter (string)
data_string = "Baim"

print("data: ", data_string)
print("bertipe: ", type(data_string))

# tipe data biner true/false (boolean)
data_bool1 = True
data_bool2 = False

print("data: ", data_bool1)
print("bertipe: ", type(data_bool1))
print("data: ", data_bool2)
print("bertipe: ", type(data_bool2))

## tipe data khusus

# bilangan kompleks
data_complex = complex(2,3)

print("data: ", data_complex)
print("bertipe: ", type(data_complex))

# tipe data dari bahasa c
from ctypes import c_double, c_char

data_c_double = c_double(10.5823)
data_c_char = c_char(b'A')

print("data: ", data_c_double.value)
print("bertipe: ", type(data_c_double))
print("data: ", data_c_char.value)
print("bertipe: ", type(data_c_char))