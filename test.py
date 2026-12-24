str1 = input("Enter a Phrase: ")
str2 = input("Enter another Phrase: ")
str1 = str1.replace(" ", "")
str2 = str2.replace(" ", "")
str1 = str1.casefold()
str2 = str2.casefold()
for i in str1:
    if i.isalpha():
        if str1.count(i) != str2.count(i):
            print("The phrases are not anagrams.")
            break
else:
    print("The phrases are anagrams.")
