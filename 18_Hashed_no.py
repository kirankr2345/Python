# Input : 21
# Output : Yes ' It's a Harshad Number.
# Explanation : The sum of the digits of 21 is 3 i.e 2 + 1. As the number 21 is divisible by 3, It's a Harshad Number.

def hashed(n):
    sum = 0
    for i in str(n):
        sum += int(i)
        if n % sum == 0:
            print("Yes ' It's a Harshad Number.")
        else:
            print("No ' It's not a Harshad Number.")
n = int(input("Enter the num : "))
hashed(n)