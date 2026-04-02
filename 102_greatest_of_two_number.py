# num1  = int(input("Enter the first number : "))
# num2  = int(input("Enter the second number : "))

# if(num1 > num2):
#     print(f" number {num1} is greather then number {num2}")
# else:
#     print(f" number {num2} is greather then number {num1}")
   
from functools import reduce
n = [43,43,54,65,6567,76,7]
def greather(a,b):
    if(a>b):
        return a
    return b

result = reduce(greather,n)
print(result)