# list data number
data_angka = [1, 2, 3, 4, 5]
print(data_angka)

# list data string
data_string = ["ibrahim", "apri", "falah"]
print(data_string)

#list data bool
data_bool = [True, False, True, False]
print(data_bool)

#list data campuran
data_campur = [1, "ibrahim", True]
print(data_campur)

##cara alternatif membuat list
data_range = range(0, 10, 2) #range(start, stop, step)
print(data_range)

data_list = list(data_range)
print(data_list)

#membuat list denga for loop, list comprehension
list_for = [i for i in range(0, 10)]
print(list_for)

list_for = [i ** 2 for i in range(0, 10)]
print(list_for)

#membuat list pake for pake if
list_for_if = [i for i in range(0, 10) if i != 5]
print(list_for_if)

list_for_if = [i * 2 for i in range(0, 10) if i % 2 == 0]
print(list_for_if)

list_for_if = [i ** 2 for i in range(0, 10) if i % 2 != 0]
print(list_for_if)
