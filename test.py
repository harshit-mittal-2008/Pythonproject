amount = input("Enter the amount paid : ")
card_number = input("Enter the card number : ")
hidden_card_number = "X" * 4 + " "
shown_card_number = card_number[-4:]

print("Amount $ " + amount + " has been")
print("debited from your card")
print(hidden_card_number * 3 + shown_card_number)
