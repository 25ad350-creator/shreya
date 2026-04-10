#to print pattern
n=int(input("Enter range:"))
for i in range(n):
    for j in range(i):
        print("*",end=" ")
print()