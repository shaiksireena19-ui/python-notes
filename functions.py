def greet():
    print("welcome to python function")
greet()

#passing parameters and arguments
def greet_user(name):
    print("hello,",name)

#calling function with arguments
greet_user("siri")
greet_user("siri")

#positional arguments
def add(a,b):
    print("sum is:",a + b)
add(5,10)

#keyword arguments
def introduce(name,age):
    print(f"my name is {name} and iam {age} years old")
introduce(age = 18,name = "siri")
introduce(age = 19,name = "meena")


#default arguments
def greet(name = "guest"):
    print("hello,",name)
greet()
greet('siri')

#1.
a = int(input("enter first number:"))
b = int(input("enter second number:"))
def mul(a,b):
    print("mul is:",a * b)
mul(a,b)

#2.
num = int(input("enter the number:"))
def check(num):
    if num % 2 == 0:
        print(f"{num} is a even number")
    else: 
        print(f"{num} is a odd number")
check(num)

#3.
n1 = int(input("enter the number:"))
def factorial(n):
    result = 1
    for i in range(1,n+1):
      result *= i
    return result
print(factorial(n1))


#4.
n1 = int(input("enter first num:"))
n2 = int(input("enter second num:"))
n3 = int(input("enter third num:"))
def largest_of_three(a,b,c):
    if  a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c
print(largest_of_three(n1,n2,n3))
    
#5.
str = input("enter the name:")
def reverse_string(s):
    return s[::-1]
print(reverse_string(str)) 

#6.
word = input("enter the name:")
def count_vowels(word):
    vowels = "aeiouAEIOU"
    count = 0
    for char in word:
        if char in vowels:
            count = count + 1
    return count
print(count_vowels(word))