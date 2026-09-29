item1_name = input("Enter the name of item : ")
item1_price = input("Enter the price of item : ")

item2_name = input("Enter the name of item : ")
item2_price = input("Enter the price of item : ")

item3_name = input("Enter the name of item : ")
item3_price = input("Enter the price of item : ")

item4_name = input("Enter the name of item : ")
item4_price = input("Enter the price of item : ")

dash1 = 30 - len(item1_name) - len(item1_price)
dash2 = 30 - len(item2_name) - len(item2_price)
dash3 = 30 - len(item3_name) - len(item3_price)
dash4 = 30 - len(item4_name) - len(item4_price)

print(item1_name + " " + "-" * dash1 + " " + "$" + item1_price)
print(item2_name + " " + "-" * dash2 + " " + "$" + item2_price)
print(item3_name + " " + "-" * dash3 + " " + "$" + item3_price)
print(item4_name + " " + "-" * dash4 + " " + "$" + item4_price)
