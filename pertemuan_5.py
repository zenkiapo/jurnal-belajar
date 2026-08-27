#tugas 1
km = 12.25
miles = 7.38

kilometer_miles = km * 0.621371
miles_kilometer = miles *1.609344

print(miles_kilometer)
print(kilometer_miles)

#tugas 2
a = float(input("masukan variabel a :"))
b = float(input("masukan variabel b :"))

penjumlahan = a + b
pengurangan = a - b
perkalian = a * b
pembagian = a / b

print(penjumlahan)
print(pengurangan)
print(perkalian)
print(pembagian)


#tugas 3
#cara 1
x = float(input("Masukkan nilai x: "))

d1 = x + 1/x
d2 = x + 1/d1
d3 = x + 1/d2
y = 1/d3

print("y =", y)



#cara 2
x = float(input("Masukkan nilai x: "))

d = x
for i in range(3):
    d = x + 1/d

y = 1/d
print("y =", y)




#cara3
x = float(input("Masukkan nilai x: "))
y = 1 / (x + 1/(x + 1/(x + 1/x)))
print("y =", y)