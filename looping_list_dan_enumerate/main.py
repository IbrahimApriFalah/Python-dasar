#for loop
print("for loop")
data_angka = [2,4,1,3,7,7,9,6]

for angka in data_angka:
  print(f"angka: {angka}")

data_peserta = ["Ibrahim", "Apri", "Falah"]

for nama in data_peserta:
  print(f"peserta: {nama}")

#for loop dan range
print("\nfor loop dan range")
data_angka = [6,4,10,8,4]

panjang = len(data_angka)

for i in range(panjang):
  print(f"angka: {data_angka[i]}")

#while loop
print("\nwhile loop")
data_angka = [6,4,10,8,4]

panjang = len(data_angka)
i = 0

while i < panjang:
  print(f"angka: {data_angka[i]}")
  i += 1

#list comprehension
print("\nlist comprehension")
data = ["Ibrahim",23,30,"Raisya"]

[print(f"data: {i}") for i in data]

angka = [6,4,10,8,4]
print(f"angka {angka}")

angka_kuadrat = [i**2 for i in angka]
print(f"angka kuadrat{angka_kuadrat}")

#enumerate
print("\nenumerate")
data_list = ["Ibrahim",23,30,"Raisya"]

for index, data in enumerate(data_list):
  print(f"index: {index}, data: {data}")