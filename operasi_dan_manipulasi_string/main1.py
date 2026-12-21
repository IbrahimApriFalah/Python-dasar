#operator dalam bentuk methods

#merubah case dari string
#merubah semua ke upper case
print("=====UPPER CASE=====")
salam = "bro!"
print("Before: " + salam)

salam = salam.upper()
print("After: " + salam)

#merubah semua ke lower case
print("\n=====LOWER CASE=====")
alay = "aKuu SayangGg bAngeTtt SAMAAA kamUUuu"
print("Before: " + alay)

alay = alay.lower()
print("After: " + alay)

#pengecekan dengan isX method
#contoh pengecekan lower case
print("\n=====PENGECEKAN LOWER CASE=====")
salam = "sist"
print(salam)

apakah_lower = salam.islower() #hasilnya boolean, jadi harus casting str buat print dibawah
print("Apakah " + salam + " lower case: " + str(apakah_lower))

apakah_upper = salam.isupper() #hasilnya boolean, jadi harus casting str buat print dibawah
print("Apakah " + salam + " upper case: " + str(apakah_upper))

#isalpha() ---> untuk mengecek semuanya huruf
print("\n=====PENGECEKAN IS ALPHA()=====")
film = "500 Days of Summer"
print(film)

apakah_alpha = film.isalpha()
print("Apakah " + film + " isalpha(): " + str(apakah_alpha))

#isalnumn() ---> hanya huruf dan angka tanpa karakter unik
print("\n=====PENGECEKAN IS ALNUM()=====")
music = "10,000 Hours"
print(music)

apakah_alnum = music.isalnum()
print("Apakah " + music + " isalnum(): " + str(apakah_alnum))

#isdecimal() ---> angka saja
print("\n=====PENGECEKAN IS DECIMAL()=====")
lagu = "2112"
print(lagu)

apakah_decimal = lagu.isdecimal()
print("Apakah " + lagu + " isdecimal(): " + str(apakah_decimal))

#isspace() ---> " ", "\t", "\n"
print("\n=====PENGECEKAN IS SPACE()=====")
olahraga = "Sepak takraw"
print(olahraga)

apakah_space = olahraga.isspace()
print("Apakah " + olahraga + " isspace(): " + str(apakah_space))

#istitle() ---> semua kata dimulai dengan huruf besar
print("\n=====PENGECEKAN IS TITLE()=====")
judul = "The Pyschology of Money"
print(judul)

apakah_title = judul.istitle()
print("Apakah " + judul + " istitle(): " + str(apakah_title))

#pengecekan komponen startswith() endswith() (case sensitive)
print("\n=====PENGECEKAN STARTSWITH()=====")
cek_start = "Ibrahim Apri Falah".startswith("ibrahim")
print("Start = " + str(cek_start))

cek_end = "Ibrahim Apri Falah".endswith("Falah")
print("End = " + str(cek_end))

#penggabungan komponen join() split()
print("\n=====PENGGABUNGAN=====")
data1 = ['aku', 'sayang', 'banget', 'sama', 'kamu']
print(data1)

gabung = ' '.join(data1)
print(gabung)

print("\n=====PEMISAHAN=====")
data2 = "aku sayang banget sama kamu"
print(data2)

print(data2.split(' '))

#alokasi karakter rjust(), ljust(), center()
print("\n=====ALOKASI KARAKTER=====")
kanan = "kanan".rjust(20, "-")
print("'" + kanan + "'")

kiri = "kiri".ljust(20, "-")
print("'" + kiri + "'")

center = "center".center(20, "-")
print("'" + center + "'")

#strip()
print("\n=====MENGHAPUS KARAKTER=====")
kanan = "----------kanan----------".rstrip("-")
print("'" + kanan + "'")

kiri = "----------kiri----------".lstrip("-")
print("'" + kiri + "'")

center = "----------center----------".strip("-")
print("'" + center + "'")

#replace()
print("\n=====MENGHAPUS SEMUA KARAKTER=====")
kanan = "----------kanan----------".replace("-", "")
print("'" + kanan + "'")

kiri = "----------kiri----------".replace("-", "")
print("'" + kiri + "'")

center = "----------center----------".replace("-", "")
print("'" + center + "'")