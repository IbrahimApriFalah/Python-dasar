#Latihan logika dan komparasi

#membuat gabungan area rentang dari angka
#+++++3-----10+++++
angka = float(input("\nMasukkan angka yang bernilai kurang dari 3 atau lebih besar dari 10: "))

#memeriksa angka < 3
isKurangDari = (angka < 3)
print("Kurang dari 3:", isKurangDari)

#memeriksa angka > 10
isLebihDari = (angka > 10)
print("Lebih dari 10:", isLebihDari)

isCorrect = isKurangDari or isLebihDari
print("Angka yang anda masukkan:", isCorrect)

#-----3+++++10-----
angka = float(input("\nMasukkan angka yang bernilai lebih dari 3 dan kurang dari 10: "))

#memeriksa angka > 3 dan < 10
isCorrect = (angka > 3 and angka < 10)
print("Lebih dari 3, juga kurang dari 10:", isCorrect)
print("Kurang dari 10, juga lebih dari 3:", isCorrect)
print("Angka yang anda masukkan:", isCorrect)
