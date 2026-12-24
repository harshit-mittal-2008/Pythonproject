str = input("Enter a Phrase: ")
clean = ""
for i in str:
    if i.isalpha() or i.isspace():
        clean = clean + i
    else:
        clean = clean + " "
print(clean)
