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