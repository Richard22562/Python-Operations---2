Height=float(input("Type your Height in inches:"))
Weight=float(input("enter your weight in pounds:"))

BMI=(Weight*703)/(Height*Height)
print(f"Your BMI is: {BMI}")

if BMI<=18.5:
    print("You are underweight")
elif BMI<=24.9:
    print("You are normal weight")
elif BMI<=29.9:
    print("you are overweight")
elif BMI<=34.9:
    print("you are obesse")
else:
    print("you are very obesse")