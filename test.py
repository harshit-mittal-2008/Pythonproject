str = input("Enter a Phrase: ")
str = str.replace(" ", "")
str = str.casefold()
revstr = str[::-1]
if str == revstr:
    print("The phrase is a palindrome.")
else:
    print("The phrase is not a palindrome.")
