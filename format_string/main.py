#contoh generic

#string
nama = "Baim"
format_str = f"Hallo {nama}"
print(format_str)

#boolean
bool = True
format_str = f"boolean = {bool}"
print(format_str)

#angka
angka = 2008.33
format_str = f"angka = {angka}"
print(format_str)

#bilangan bulat
angka = 23
format_str = f"bilangan bulat = {angka:d}"
print(format_str)

#bilangan dengan ordo ribuan
angka = 1999
format_str = f"bilangan ribuan = {angka:,}"
print(format_str)

#bilangan decimmal
angka = 2008.321
format_str = f"angka = {angka:.2f}"
print(format_str)

#menampilkan leading zero
angka = 2008.321
format_str = f"angka = {angka:010.2f}"
print(format_str)

#menampilkan tanda (+) atau (-)
angka_min = -2
angka_plus = 3.14
format_min = f"angka min = {angka_min}"
format_plus = f"angka plus = {angka_plus:+.2f}"
print(format_min)
print(format_plus)

#memformat persen
persentase = 0.055
format_persen = f"angka persen = {persentase:.2%}"
print(format_persen)

#melakukan operasi artimatika di dalam placeholder
harga = 15000
jumlah = 3
format_str = f"harga total = Rp{harga * jumlah:,}"
print(format_str)

#format angka lain (binary, octal, hexadecimal)
angka = 255
format_binary = f"binary = {bin(angka)}"
format_octal = f"octal = {oct(angka)}"
format_hex =  f"hexadecimal = {hex(angka)}"

print(f"angka = {angka}")
print(format_binary)
print(format_octal)
print(format_hex)
