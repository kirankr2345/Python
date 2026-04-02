n = int(input("Enter the number : "))
flag = 0
for i in range(2, n):
    if(n % i == 0):
        flag = 1 
        break
if(flag == 1):
    print(f" Not an prime number ,which is divided by {i}")
else:
    print("prime")