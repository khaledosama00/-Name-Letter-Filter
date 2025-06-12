names = [ "khaled", "Ahamed", "Mohamed", "Ali"]

letter = input("Enter a letter to search for:").lower()

print("\nNames that cotain the letter:")

for name in names:
    if letter in name.lower():
        print(name)


