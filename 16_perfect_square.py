from math import sqrt
def perfect_square(n):
    if n < 0:
        return False
    root = int(sqrt(n))
    print(root)
    return root *root == n

n = int(input("Enter the number :"))
print(perfect_square(n))