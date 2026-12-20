#setiap hasil dari operasi komparasi adalah boolean 
#<, >, <=, >=, ==, !=, is, is not


x = int(input("Masukkan nilai x untuk dijadikan perbandingan: "))
y = int(input("Masukkan nilai y untuk dijadikan perbandingan: "))

print("Nilai X =", x)
print("Nilai Y =", y)

#lebih kecil dari (<, <=)
print("\n=====PERBANDINGAN LEBIH KECIL=====")
nilai = int(input(f"Masukkan nilai untuk dibandingkan dengan {x} dan {y}: "))

hasil_x = nilai < x
hasil_y = nilai <= y

print("Apakah", nilai, '<', x, '=', hasil_x)
print("Apakah", nilai, '<=', y, '=', hasil_y)

#lebih besar dari (>, >=)
print("\n=====PERBANDINGAN LEBIH BESAR=====")
nilai = int(input(f"Masukkan nilai untuk dibandingkan dengan {x} dan {y}: "))

hasil_x = nilai > x
hasil_y = nilai >= y

print("Apakah", nilai, '>', x, '=', hasil_x)
print("Apakah", nilai, '>=', y, '=', hasil_y)

#sama dengan dan tidak sama dengan (==, !=)
print("\n=====PERBANDINGAN SENILAI=====")
nilai = int(input(f"Masukkan nilai untuk dibandingkan dengan {x} dan {y}: "))

hasil_x = nilai == x
hasil_y = nilai != y

print("Apakah", nilai, '==', x, '=', hasil_x)
print("Apakah", nilai, '!=', y, '=', hasil_y)

#'is' sebagai komparasi object identity (a = b) bukan untuk literal (a = 5)
print("\n=====PERBANDINGAN IS & IS NOT=====")
a = int(input("Masukkan nilai a: ")) 
b = int(input("Masukkan nilai b: "))

print("Nilai a = ", a, ", id = ", hex(id(a)))
print("Nilai b = ", b, ", id = ", hex(id(b)))

hasil_is = a is b
hasil_is_not = a is not b

print("a is b = ", hasil_is)
print("a is not b = ", hasil_is_not)
