import datetime as dt

hari_ini = dt.date.today()
print(hari_ini)
print(f"Hari ini adalah hari {hari_ini:%A, %d %B %Y}")

tanggal = dt.date(2008, 3, 23)
print(f"\n{tanggal}")
print(f"Hari lengkap        : {tanggal:%A}")
print(f"Hari singkat        : {tanggal:%a}")
print(f"Nomor hari          : {tanggal:%w}")
print(f"Tanggal             : {tanggal:%d}")
print(f"Bulan lengkap       : {tanggal:%B}")
print(f"Bulan singkat       : {tanggal:%b}")
print(f"Nomor bulan         : {tanggal:%m}")
print(f"Tahun               : {tanggal:%Y}")
print(f"Tahun 2 digit       : {tanggal:%y}")
print(f"Hari ke dalam tahun : {tanggal:%j}")

print("\nSilahkan masukkan tanggal, bulan, dan tahun lahir anda! ")
tanggal = int(input("Tanggal\t: "))
bulan = int(input("Bulan\t: "))
tahun = int(input("Tahun\t: "))

tanggal_lahir = dt.date(tahun, bulan, tanggal)
print("\nDATA ANDA TERSIMPAN")
print(f"Tanggal lahir anda\t: {tanggal_lahir:%d %B %Y}")
print(f"Harinya adalah\t\t: {tanggal_lahir:%A}")
print(f"Bulannya adalah\t\t: {tanggal_lahir:%B}")
print(f"Tahunnya adalah\t\t: {tanggal_lahir:%Y}")

hari_ini = dt.date.today()
print(f"\nHari ini tanggal\t: {hari_ini:%d %B %Y}")

umur_hari = (hari_ini - tanggal_lahir).days
umur_tahun = umur_hari // 365 
umur_bulan_sisa = (umur_hari % 365) // 30
umur_hari_sisa = (umur_hari % 365) % 30

print(f"Umur anda adalah\t: {umur_tahun} tahun, {umur_bulan_sisa} bulan, {umur_hari_sisa} hari")