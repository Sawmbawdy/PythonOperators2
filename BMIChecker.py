height = float(input("Enter your height in meters: "))
weight = float(input("Enter your weight in kilograms: "))

Bmi = weight/(height ** 2)

print("Your BMI is:", Bmi)

if Bmi < 18.49:
    print("You are underweight.")
elif 18.5 < Bmi <= 24.9:
    print("You have a normal weight.")
elif 25 <= Bmi <= 29.9:
    print("You are overweight.")
elif 30 <= Bmi <= 34.9:
    print("You are severely overweight.")
elif Bmi >= 39.9:
    print("You are obese.")