a = str(input("Enter a string: "))
b = str(input("Enter another string: "))
c = str(input("Enter a third string: "))

if a != b and a != c and b != c:
    print("All inputs are different.")
elif a == b and a == c and b == c:
    print("All inputs are the same.")
else:
    print("Some inputs are the same, some are different.")
