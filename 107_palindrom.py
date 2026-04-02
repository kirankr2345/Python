# def palindrome(word):
#     pal = []
#     for i in word:
#         reverse = i[::-1]
#         if i == reverse:
#             return pal.append(i)
#         else:
#             print("no word is there")
#     print(pal)
# word = ["kiran", "malayalam", "apa"]

# palindrome(word)




# num  = "fgbnf"
# if(type(num) == str):
#     reverce = num[::-1]
#     if num == reverce:
#         print("palindrome")
#     else:
#         print("not an palindrome")
# else:
#     reverse = int(str(num)[::-1])
#     if num  == reverse:
#         print("palindome")
#     else:
        # print("not an palindrome")




# string  = "kiran"
# for i in range(0, len(string) + 1):
#     reverse = string[len(string) - i -1 ]
#     print(reverse)


string = "kiran"
reverse = "".join(reversed(string))
print(reverse)