bol = int(input("Enter 1 or 0: "))
bol2 = int(input("Enter 1 or 0 again: "))

if bol not in [0, 1] or bol2 not in [0, 1]:
    print("Invalid input. Please enter 1 or 0.")
    exit()
if bol and bol2:
    print("Both values are True.")
elif not bol and not bol2:
    print("Both values are False.")
elif bol or bol2:
    print("At least one value is True.")
    