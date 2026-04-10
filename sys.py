#creating a calculator

do=input("what do you want to do?1. add\n2.subtract\n3.multiply\n4.divide\n:")
a=int(input("enter no 1:"))
b=int(input("enter no 2:"))
addition=a+b
subtraction=a-b
multiply=a*b
divide=a/b
if do=="add":
    print(addition)
elif do=="subtract":
    print(subtraction)
elif do=="multiply":
    print(multiply)
elif do=="divide":
    print(divide)
else:
    print("Error!! choose from the options only")

