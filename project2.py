print("Siddharth's BMI calculator")
h = float(input("Enter your height in meters: "))
w = float(input("Enter your weight in kilograms: "))

bmi = w / (h*h)
print(bmi)
if (bmi <= 18.4):
    print("You are underweight")

elif bmi > 18.4 or bmi <=24.9:
    print("You are healthy")

elif bmi> 25 or bmi <= 29.9:
    print("You are overweight!")

else:
    print("You are obese!")
    

