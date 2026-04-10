def sum(nums):
    s=0
    for i in nums:
        s=s+i
        if s==target:
            t=nums.index(target)
            return t
nums=[]

n=int(input("enter range:"))
for i in range(n):
    a=int(input("enter elements:"))
    nums.append(a)
print(f"array is {nums}")
target=int(input("enter target number:"))
print("target found in",sum(nums))

