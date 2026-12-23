#if inline
nama = input("Siapa nama anda: ")
if nama.casefold() == "Baim".casefold(): print(f"Hallo {nama}")
print(f"Terima kasih {nama}")

# if indentation
nama = input("\nSiapa nama anda: ")
if nama.casefold() == "Baim".casefold():
  print(f"Hallo {nama}")
  print("Salam kenal")
print(f"Terima kasih {nama}")

# else statement
nama = input("\nSiapa nama anda: ")
if nama.casefold() == "Baim".casefold():
  print(f"Hallo {nama}")
else:
  print(f"{nama} tidak ada di dalam daftar nama") 
print(f"Terima kasih {nama}")