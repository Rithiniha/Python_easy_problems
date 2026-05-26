num =int(input("Enter num: "))
num2=str(num)
n= len(num2)
sum1=0
for i in num2:
    sum1 += int(i)**n
if sum1==num:
    print("Armstrong")
else:
    print("Not Armstrong")
