#Level 1: Simple Conditions (Getting started)

#1. Take a number and print whether it's positive, negative, or zero
num = int(input("ENTER A NUMBER : "))
if num > 0:
    print("positive")
    
elif num < 0 :
    print("negative")
    
else:
    print("zero")
    
#2. Check if a number is even or odd
num = int(input("ENTER A NUMBER : "))
if num % 2 == 0:  # %= modulus which checks remainder 
    print("even")
    
else:
    print("odd")
    
#3. Check if a number is divisible by 5.
num = int(input("ENTER A NUMBER : "))
if num % 5 == 0:
    print("divisible by 5")
else:
    print("not divisible by 5")

# 4. Check if a number is divisible by both 3 and 5.
num = int(input("ENTER A NUMBER : ")) 
if num % 3 == 0 and num % 5 == 0:  ## and = checking both condition 
    print("divisible by both 3 and 5")
    
else:
    print("not divisible by both 3 and 5")

#5. Check if a given year is a leap year.
year = int(input("ENTER A YEAR : "))
if year % 4 == 0:  # 4 because Earth's orbit is ~365.25 days; each year's 
    # extra 0.25 day adds up to 1 extra day every 4 years.
    print("leap year")
else:
    print("not a leap year")
    
#6. Take two numbers and print the larger one
n1 = int(input("ENTER FIRST NUMBER : "))
n2 = int(input("ENTER SECOND NUMBER : "))
if n1 > n2:
    print(n1, "means n1 is larger")
    
else:
    print(n2, "means n2 is larger")

#7. Take three numbers and print the larger one
n1 = int(input("ENTER FIRST NUMBER : "))
n2 = int(input("ENTER SECOND NUMBER : "))
n3 = int(input("ENTER THIRD NUMBER : "))
if n1 > n2 and n1 > n3:
    print(n1, "is the largest")
elif n2 > n1 and n2 > n3:
    print(n2, "is the largest")
else:
    print(n3, "is the largest")
    
#8. take a temprature value and print cold, warm or hot using range conditions
temp = int(input("ENTER TEMPERATURE : "))
if temp < 10:
    print("cold") 
elif temp < 30:
    print("warm")
else:
    print("hot")

#9. Take a character and check if it's a vowel or consonant
char = input("ENTER A CHARACTER : ")
if char in 'aeiouAEIOU':#repeated bcus python is case sensitive 
    print("vowel")
else:
    print("consonant")
    
#10. Take a character and check whether it’s uppercase, lowercase, a digit, or a special
#character.
char = input("ENTER A CHARACTER : ")
if char.isupper():
    print("uppercase")
elif char.islower():
    print("lowercase")
elif char.isdigit():
    print("digit")
else:
    print("special character")
