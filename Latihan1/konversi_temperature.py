#latihan konversi satuan temperature

#program konversi celcius ke satuan lain
print("\n===PROGRAM KONVERSI TEMPERATUR===\n")

celcius = float(input("Masukkan suhu dalam celcius: "))
print("Suhu adalah:", celcius, "Celcius")

#reaumur
reaumur = (4 / 5) * celcius
print("Suhu dalam reaumur adalah:", reaumur, "Reaumur")

#fahrenheit
fahrenheit = ((9 / 5) * celcius) + 32
print("Suhu dalam fahrenheit adalah:", fahrenheit, "Fahrenheit")

#kelvin
kelvin = celcius + 273
print("Suhu dalam kelvin adalah:", kelvin, "Kelvin")