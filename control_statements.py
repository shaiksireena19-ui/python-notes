# CONTROL STATEMENTS IN PYTHON
#1.The IF statement:
age = 20
if age >= 18:
    print("you are eligible to vote")
else:
    print("you are not eligible to vote")

#2.The IF-ELSE statement:
num = 15
if num % 2 == 0:
    print(f"{num} is an even number")
else:
    print(f"{num} is an odd number")


#3.The IF-ELIF-ELSE statement:
score = 67
if score > 90:
    grade = "A"
elif score > 80:
    grade = "B"
elif score > 70:
    grade = "C"
elif score > 60:
    grade = "D"
elif score > 50:
    grade = "E"
else:
    grade = "F"

print("The IF-ELIF-ELSE statement")
print(f"A score of {score} gets a grade of {grade}")
#f-string or formatted string
print(f"A score of " + str(score) + " gets a grade of " + str(grade))

#4.Nested IF statement:
num = -34                                                                                                         
if num > 0:
    if num > 25:
        if num > 50:
            if num > 75:
                print("the Nested IF-ELSE statement")
else:                                     
    print("The Nested IF-ELSE statement")
    print(f"{num} is not greater than 75.")
    