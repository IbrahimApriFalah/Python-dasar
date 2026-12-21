data = "Ini adalah string" 
print(data)
print(type(data))

# cara membuat string
# 1. menggunakan single quote ('....') atau double quote ("....")
# 2. menggunakan backslash (\)
# 3. menggunakan raw string (r'')
# 4. menggunakan multiline literal string (""" ......""")
# 4. menggunakan multiline literal string dan raw (r""" ......""")


#('....') atau ("....")
data = '\nMenggunakan single quote'
print(data)

data = "Menggunakan double quote\n"
print(data)

#(\)
print('Mari kita shalat jum\'at')
print('g\'day, isn\'t it?')
print("C:\\User\\Baim\n")

#(r'string')
print(r'C:\new folder')

#(""" ......""")
print("""
Nama\t: Ibrahim Apri Falah
Usia\t: 18 tahun
""")

#(r""" ......""")
print(r"""
Nama: Ibrahim Apri Falah
Usia: 18 tahun
Website: www.baim.com/newID
""")

#(f"string")
print("\n=====COBA DIALOG=====")
nama = input("Siapa nama anda: ")
print(f'"Halo {nama}!, senang berkenalan dengan anda."')

usia = input("\nBerapa usia anda: ")
print(f'"Data tersimpan. Anda berusia {usia} tahun."')
