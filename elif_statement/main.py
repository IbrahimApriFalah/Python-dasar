#elif = else if statement
nama = input("Siapa nama anda: ")
if nama.casefold() == "Baim".casefold(): #kondisi 1
  print(f"Hallo {nama}") #aksi true 1
elif nama.casefold() == "Falah".casefold(): #kondisi 2
  print(f"Hai {nama}") #aksi true 2
elif nama.casefold() == "Ibrahim".casefold(): #kondisi 3
  print(f"Hey {nama}") #aksi true 3
else:
  print(f"{nama} tidak ada di dalam daftar nama") #aksi false
print(f"Terima kasih {nama}")