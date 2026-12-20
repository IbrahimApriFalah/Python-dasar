#operasi logika atau booleean
#not, or, and, xor

#not
print("\n=====NOT=====")
a = True
b = not a

print("data a =", a)
print("data b =", b)

#or (jika salah satu true, maka hasilnya adalah true)
print("\n=====OR=====")
a = True
b = True
c = a or b
print(a, "OR", b, "=", c)

a = False
b = False
c = a or b
print(a, "OR", b, "=", c)

a = True
b = False
c = a or b
print(a, "OR", b, "=", c)

a = False
b = True
c = a or b
print(a, "OR", b, "=", c)

#and (akan true jika dua-duanya true)
print("\n=====AND=====")
a = True
b = True
c = a and b
print(a, "AND", b, "=", c)

a = False
b = False
c = a and b
print(a, "AND", b, "=", c)

a = True
b = False
c = a and b
print(a, "AND", b, "=", c)

a = False
b = True
c = a and b
print(a, "AND", b, "=", c)

#xor (akan true jika salah satu true dan sisanya false)
print("\n==XOR=====")
a = True
b = True
c = a ^ b
print(a, "XOR", b, "=", c)

a = False
b = False
c = a ^ b
print(a, "XOR", b, "=", c)

a = True
b = False
c = a ^ b
print(a, "XOR", b, "=", c)

a = False
b = True
c = a ^ b
print(a, "XOR", b, "=", c)