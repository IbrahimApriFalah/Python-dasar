''' 
membuat rentang angka
1. -----0+++++5-----8+++++11-----
2. +++++0-----5+++++8-----11+++++
'''
#1.
angka = float(input("\nMasukkan angka yang lebih dari 0 dan kurang dari 5 atau lebih dari 8 dan kurang dari 11: "))

#memerikasa > 0 dan < 5
isCorrect1 = (angka > 0 and angka < 5)
print(f"{angka} > 0 AND {angka} < 5 =", isCorrect1) 

#memerikasa > 8 dan < 11
isCorrect2 = (angka > 8 and angka < 11)
print(f"{angka} > 8 AND {angka} < 11 =", isCorrect2) 

#memeriksa angka yang dimasukkan
isCorrect = isCorrect1 or isCorrect2
print("Angka yang anda masukkan: ", isCorrect)

#2.
angka = float(input("\nMasukkan angka yang kurang dari 0 atau lebih dari 5 dan kurang dari 8 atau lebih dari 11: "))

#memerikasa < 0 
isCorrect1 = (angka < 0)
print(f"{angka} < 0 =", isCorrect1) 

#memerikasa > 5 dan < 8
isCorrect2 = (angka > 5 and angka < 8)
print(f"{angka} > 5 AND {angka} < 8 =", isCorrect2) 

#memerikasa > 11
isCorrect3 = (angka > 11)
print(f"{angka} > 11 =", isCorrect3) 

#memeriksa angka yang dimasukkan
isCorrect = isCorrect1 or isCorrect2 or isCorrect3
print("Angka yang anda masukkan: ", isCorrect)