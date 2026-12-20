#data yang dimasukkan pasti / akan selalu string jika tidak dicasting
data = input("Masukkan nama: ")
print("data: ", data, ", type: ", type(data))

#jika ingin mengambil int / float, maka
angka_int = int(input("Masukkan bilangan bulat: "))
print("data: ", angka_int, ", type: ", type(angka_int))

angka_float = float(input("Masukkan bilangan decimal: "))
print("data: ", angka_float, ", type: ", type(angka_float))

#jika ingin engambil boolean, maka
biner = bool(input("Masukkan nilai boolean: ")) #akan selalu true karena blum dicasting ke int
print("data: ", biner, ", type: ", type(biner))

biner = bool(int(input("Masukkan nilai boolean: "))) #setelah dicasting ke int dulu baru benar (jika input nilai 0 maka false, selain 0 maka true)
print("data: ", biner, ", type: ", type(biner))