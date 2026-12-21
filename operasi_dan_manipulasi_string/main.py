#operasi dan manipulasi string

#menyambung string (concatenate)
nama_pertama = "Ibrahim"
nama_tengah = "Apri"
nama_belakang = "Falah"

nama_lengkap = nama_pertama + " " + nama_tengah + " " +nama_belakang 
print(nama_lengkap)

#menghitung panjang string
panjang = len(nama_lengkap)
print("Panjang dari " + nama_lengkap + " = ", str(panjang))

#operator untuk string
#mengecek apakah ada komponen char atau string di string (in atau not in)
cek_huruf = input("Masukkan huruf yang ingin di cek: ")
status = cek_huruf.lower() in nama_lengkap.lower()
print("huruf " + cek_huruf + " ada di " + nama_lengkap + " = " + str(status))

#mengulang string
print(10*"wk")
print("wk"*10)

#indexing
print("Index ke-0 dari " + nama_lengkap + ": " + nama_lengkap[0])
print("Index ke-1 dari " + nama_lengkap + ": " + nama_lengkap[1])
print("Index ke-(-1) dari " + nama_lengkap + ": " + nama_lengkap[-1])
print("Index ke-(-5) dari " + nama_lengkap + ": " + nama_lengkap[-5])
print("Index ke-[8:11] dari " + nama_lengkap + ": " + nama_lengkap[8:12])
print("Index ke-[0, 2, 4, 6, 8, 10] dari " + nama_lengkap + ": " + nama_lengkap[0:10:2]) #dari index-0 sampai index-10 dengan implement 2

#item paling kecil
print("Paling kecil: " + min(nama_lengkap))

#item paling besar
print("Paling besar: " + max(nama_lengkap))

ascii_code_min = ord(min(nama_lengkap))
print("ASCII code untuk " + min(nama_lengkap) + ": " + str(ascii_code_min))

ascii_code_max = ord(max(nama_lengkap))
print("ASCII code untuk " + max(nama_lengkap) + ": " + str(ascii_code_max))

#dalam bentuk method
nama = input("Masukkan nama: ")
print("Nama anda:", nama)

dicari = input("Masukkan huruf yang ingin dihitung dalam nama: ")
jumlah = nama.lower().count(dicari.lower())
print("Jumlah huruf " + dicari + " pada " + nama + ": " + str(jumlah))