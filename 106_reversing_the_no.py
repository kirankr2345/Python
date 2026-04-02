# number = input("Enter the name")
# reverse = (number[::-1])
# print(reverse)
# string = str(number)
# print(string[::-1])

def number(n):
    string = str(n)
    reverse = string[::-1]
    return reverse


n = int(input("Enter the word : "))

print(number(n))