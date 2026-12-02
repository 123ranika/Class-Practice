height= float(input("Enter your height:"))
weight= float(input("Enter your weight:"))

bmi = weight / (height**2)
print(f"BMI is {bmi}")
if bmi<18.5: 
    print("Underweight")
elif 18.5<=bmi<=24.9:
    print("Normal weight")
elif 25<=bmi<=29.9:
    print("Overweight")
elif bmi>=30:
    print("Obese")
else:
    print("Wrong input! Try again.")