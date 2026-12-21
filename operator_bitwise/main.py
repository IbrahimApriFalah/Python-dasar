#operator bitwise, biner, binary
print("=========PROGRAM OPERATOR BITWISE==========")
a = int(input("Masukkan nilai pertama: "))
b = int(input("Masukkan nilai kedua: "))

#bitwise or (|)
c = a | b
print("\n==========OR===========")
print("Nilai:", a, ", binary:", format(a, "08b"))
print("Nilai:", b, ", binary:", format(b, "08b"))
print("---------------------------- (|)")
print("Nilai:", c, ", binary:", format(c, "08b"))

#bitwise and (&)
c = a & b
print("\n==========AND===========")
print("Nilai:", a, ", binary:", format(a, "08b"))
print("Nilai:", b, ", binary:", format(b, "08b"))
print("---------------------------- (&)")
print("Nilai:", c, ", binary:", format(c, "08b"))

#bitwise xor (^)
c = a ^ b
print("\n==========XOR===========")
print("Nilai:", a, ", binary:", format(a, "08b"))
print("Nilai:", b, ", binary:", format(b, "08b"))
print("---------------------------- (^)")
print("Nilai:", c, ", binary:", format(c, "08b"))

#bitwise not (~)
c1 = ~a
c2= ~b

d = a ^ 255 #(biner 255: 11111111)
e = b ^ 255
print("\n==========NOT===========")
print("Nilai:", a, ", binary:", format(a, "08b"))
print("---------------------------- (~)")
print("Nilai:", c1, ", binary:", format(c1, "08b"))
print("\nNilai:", b, ", binary:", format(b, "08b"))
print("---------------------------- (~)")
print("Nilai:", c2, ", binary:", format(c2, "08b"))

print("\n==========NOT 8-BIT (XOR)===========")
print("Nilai:", a, ", binary:", format(a, "08b"))
print("---------------------------- (^ 255)")
print("Nilai:", d, ", binary:", format(d, "08b"))
print("\nNilai:", b, ", binary:", format(b, "08b"))
print("---------------------------- (^ 255)")
print("Nilai:", e, ", binary:", format(e, "08b"))

#shifting
#shift right (>>)
c = a >> 2
print("\n==========>>===========")
print("Nilai:", a, ", binary:", format(a, "08b"))
print("---------------------------- (>>)")
print("Nilai:", c, ", binary:", format(c, "08b"))

#shift left (<<)
c = b << 2
print("\n==========<<===========")
print("Nilai:", b, ", binary:", format(b, "08b"))
print("---------------------------- (<<)")
print("Nilai:", c, ", binary:", format(c, "08b"))