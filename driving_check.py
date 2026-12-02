
age = int(input("what is your age: "))
if age < 1 or age > 100:
    print("invalid age!please enter an age between 1 and 100.")

elif age > 18:
    print("you can drive.")
elif age == 18:
    print("you can drive but with some restrictions.")
else:
    print("you cannot drive.")