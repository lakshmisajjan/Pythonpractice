#find largest of 3 Number
a= int(input("Enter first number"))
b = int(input("Enter Second Number"))
c= int(input("Enter 3rd number"))

if a>=b and a>=c:
    print(" Largest num is :", a)
elif b>=a and b>=c:
    print("Largest num is:", b)
else:
    print("Largest num is :", c)
