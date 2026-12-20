'''
1. konversi fahrenheit ke kelvin
2. konversi kelvin ke fahrenheit
'''

print("\n===PROGRAM KONVERSI FAHRENHEIT KE KELVIN===\n")

fahrenheit = float(input("Masukkan suhu dalam fahrenheit: "))
celcius = (5 / 9) * (fahrenheit - 32)
reaumur = (4 / 9) * (fahrenheit - 32)
kelvin = (celcius + 273.15)

print("Suhu dalam kelvin:", kelvin, "Kelvin\n")

print("\n===PROGRAM KONVERSI KELVIN KE FAHRENHEIT===\n")

kelvin = float(input("Masukkan suhu dalam kelvin: "))
celcius = (kelvin - 273.15) 
reaumur = (4 / 5) * (kelvin - 273.15)
fahrenheit = (9 / 5) * celcius + 32

print("Suhu dalam fahrenheit:", fahrenheit, "Fahrenheit\n")