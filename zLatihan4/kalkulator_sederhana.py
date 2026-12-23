"""
1. input data user -> angka_1, angka_2, operator
2. percabangan
3. hasil dan output
"""
print("\n" + 50 * "=")
print("\t\tKALKULATOR SEDERHANA")
print(50 * "=")

#input data user
angka_1 = float(input("Masukkan angka pertama\t\t: "))
angka_2 = float(input("Masukkan angka kedua\t\t: "))
operator = input("Operator (+, -, *, /, %)\t: ")

#percabangan
if operator == "+":
  hasil = angka_1 + angka_2
  print(50 * "-")
  print(f"Hasilnya adalah\t\t\t: {hasil}")
elif operator == "-":
  hasil = angka_1 - angka_2
  print(50 * "-")
  print(f"Hasilnya adalah\t\t\t: {hasil}")
elif operator == "*":
  hasil = angka_1 * angka_2
  print(50 * "-")
  print(f"Hasilnya adalah\t\t\t: {hasil}")
elif operator == "/":
  hasil = angka_1 / angka_2
  print(50 * "-")
  print(f"Hasilnya adalah\t\t\t: {hasil}")
elif operator == "%":
  hasil = angka_1 % angka_2
  print(50 * "-")
  print(f"Hasilnya adalah\t\t\t: {hasil}")
else:
  print(50 * "-")
  print("Operator tidak valid.")
print(50 * "-")

print(50 * "=")