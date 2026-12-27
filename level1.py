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

#level 2  = Nested If & Multiple Conditions

#1.Take three sides and check if they form a valid triangle.
n1 = int(input("ENTER SIDE 1 : "))
n2 = int(input("ENTER SIDE 2 : "))
n3 = int(input("ENTER SIDE 3 : "))

if n1 > 0 and n2 > 0 and n3 > 0 and n1+n2 > n3 and n2 + n3 > n1 and n1 + n3 > n2:
    print("valid triangle")
else:
    print("invalid triangle")

#2. If the sides form a valid triangle, determine whether it is equilateral, isosceles, orscalene
n1 = int(input("ENTER SIDE 1 : "))
n2 = int(input("ENTER SIDE 2 : "))
n3 = int(input("ENTER SIDE 3 : "))

if n1 == n2 and n2 == n3 and n1 == n3:
    print("equilateral triangle") #all sides are equal 
    
elif n1 == n2 or n2 == n3 or n1 == n3:
    print("isosceles triangle") #any two sides are equal 
    
else:
    print("scalene triangle")  # no sides are equal

#3. Take marks (0–100) and print the corresponding grade (A/B/C/D/F).
marks = int(input("ENTER MARKS : "))
if marks >= 90:
    print("A")
elif marks >= 80:
    print("B")
elif marks >= 60:
    print("C")
elif marks >= 40:
    print("D")
else:
    print("F")

#4.Check if one of two given numbers is a multiple of the other
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

if num1 == 0 and num2 == 0:
    print("0 and 0 (division by zero is undefined)")
elif num1 == 0 or num2 == 0:
    print("0 is a multiple of any non-zero number")
elif num1 % num2 == 0:
    print(f"{num1} is a multiple of {num2}")
elif num2 % num1 == 0:
    print(f"{num2} is a multiple of {num1}")
else:
    print("Neither is a multiple of the other")

#5. Take the hour of the day (0–23) and print “Good Morning”, “Good Afternoon”, “GoodEvening”, or “Good Night".
hour = int(input("Enter hour (0-23): "))

if hour < 0 or hour > 23:
    print("Invalid hour")
elif 5 <= hour <= 11:
    print("Good Morning")
elif 12 <= hour <= 16:
    print("Good Afternoon")
elif 17 <= hour <= 20:
    print("Good Evening")
else:
    print("Good Night")

#6. Check voting eligibility for a given age (18+).
age = int(input("Enter age: "))

if age < 0:
    print("Invalid age")
elif age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible to vote")

#7. Take two numbers and determine whether both are even, both are odd, or one is even and one is odd
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

if num1 % 2 == 0 and num2 % 2 == 0:
    print("Both are even")
elif num1 % 2 != 0 and num2 % 2 != 0:
    print("Both are odd")
else:
    print("One is even and one is odd")

#8. Take an alphabet character and check if it lies between ‘a’ and ‘m’ or ‘n’ and ‘z’.
ch = input("Enter an alphabet character: ").lower()

if len(ch) != 1 or not ch.isalpha():
    print("Not a valid alphabet character")
elif "a" <= ch <= "m":
    print("Between 'a' and 'm'")
else:
    print("Between 'n' and 'z'")

#9. Take a day number (1–7) and print the corresponding day name.
day = int(input("Enter day number (1-7): "))

days = {
    1: "Monday",
    2: "Tuesday",
    3: "Wednesday",
    4: "Thursday",
    5: "Friday",
    6: "Saturday",
    7: "Sunday",
}

print(days.get(day, "Invalid day number"))

#10.Take a month number (1–12) and print the number of days in that month (ignore leap years).
month = int(input("Enter month number (1-12): "))

if month == 2:
    print("28 days")
elif month in (4, 6, 9, 11):
    print("30 days")
elif month in (1, 3, 5, 7, 8, 10, 12):
    print("31 days")
else:
    print("Invalid month number")

#level 3 = number logic 
#1. Take a 3-digit number and check if all digits are distinct
digit = int(input("ENTER THREE DIGIT NUMBER : "))
first = digit // 100  # // = finds quotient 
second = (digit//10) % 10  # % = finds remainder
third = digit % 10
if first!= second and second != third and third != first:
    print("ALL DIGITS ARE DISTINCT")
else:
    print("NOT DISTINCT")

#2. Take a 3-digit number and determine if the middle digit is the largest, smallest, orneither
num = abs(int(input("ENTER THREE DIGIT NUMBER : "))
if 100<= num <= 999:
          a,b,c = num\\100,(num\\100)%10,num%10
    if b =max(a,b,c) and a != b and c != b:
        print("middle digit is the largest one")
    elif b == min(a,b,c) and a != b and c != b:
        print("middle digit is not largest one")
    else:
        print("middle digit is neither")

    else:
        print("enter three digit number")

#3. Take a 4-digit number and check if the first and last digits are equal
n = abs(int(input("Enter a 4-digit number: ")))

if 1000 <= n <= 9999:
    first = n // 1000
    last = n % 10

    if first == last:
        print("First and last digits are equal")
    else:
        print("First and last digits are not equal")
else:
    print("Please enter a valid 4-digit number")

#4. Check whether a given integer is single-digit, double-digit, or multi-digit.
num = abs(int(input("ENTER A NUMBER : ")))

if num < 10:
    print("single digit")
elif num < 100:
    print("double digit")
else:
    print("multi digit")

#5. Check if a number is a multiple of 7 or ends with 7
num = abs(int(input("Enter a number: ")))

if num % 7 == 0 or num % 10 == 7:
    print("The number is a multiple of 7 or ends with 7")
else:
    print("The number is neither a multiple of 7 nor ends with 7")

#6. Take coordinates (x, y) and determine which quadrant the point lies in
x = float(input("ENTER X COORDINATES: "))
y = float(input("ENTER Y COORDINATES : "))
if x >0 and y > 0 :
    print("I qudrant")
elif x < 0 and y > 0:
    print("II quadrant")
elif x < 0 and y < 0 :
    print("III quadrant")
elif x > 0 and y < 0 :
    print("IV quadrant")
elif x == 0 and y == 0:
    print("origin")
elif x == 0:
    print("on y axis")
else:
    print("on x axis")

#7.Check if an amount can be evenly divided into 2000, 500, and 100 currency notes
amount = int(input("Enter amount: "))

if amount > 0 and amount % 100 == 0:
    n2000 = amount // 2000
    amount %= 2000

    n500 = amount // 500
    amount %= 500

    n100 = amount // 100

    print(f"2000s: {n2000}, 500s: {n500}, 100s: {n100}")
else:
    print("Cannot be evenly divided")

#8. Check if a number lies within the range [100,999]
num = float(input("Enter a number: "))

if 100 <= num <= 999:
    print("The number lies within the range [100, 999]")
else:
    print("The number does not lie within the range [100, 999]")

#9.Take two angles of a triangle and compute the third angle.
a = float(input("Enter first angle: "))
b = float(input("Enter second angle: "))

if a > 0 and b > 0 and (a + b) < 180:
    third = 180 - (a + b)
    print(f"The third angle is {third}")
else:
    print("Invalid angles for a triangle")

#10. Check whether a number is a perfect square (without using the square root function)
n = int(input("Enter a number: "))

i = 0
while i * i < n:
    i += 1

if i * i == n:
    print(f"{n} is a perfect square ({i} * {i})")
else:
    print(f"{n} is not a perfect square")

# level = 4 (Logical Operators & Compound Statements)
#1. Take a character and check if it is a letter, a digit, or neither.
n = input("ENTER CHARACTER: ")
if ch.isalpha():
    print("alphabets")
elif ch.isdigit():
    print("digit")
else:
    print("neither")

#2. Take a number and print “Fizz” if divisible by 3, “Buzz” if divisible by 5, and “FizzBuzz” if divisible by both.
n = int(input("ENTER A NUMBER : "))

if n % 3 == 0 and n % 5 == 0:
    print("FIZZBUZZ")
elif n % 3 == 0:
    print("FIZZ")
elif n % 5 == 0:
    print("BUZZ")
else:
    print("take another number")

#3. Take three numbers and print the median value (neither maximum nor minimum)
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

nums = sorted([a, b, c])
print("Median:", nums[1])

#4.Take 24-hour time (hours and minutes) and print whether it is AM or PM
hours = int(input("Enter hours (0-23): "))
minutes = int(input("Enter minutes (0-59): "))

if hours < 0 or hours > 23 or minutes < 0 or minutes > 59:
    print("Invalid time")
elif hours < 12:
    print("AM")
else:
    print("PM")

#5. Take income and age, and check if eligible for tax (age > 18 and income > 5 L)
income = float(input("ENTER INCOME :"))
age = int(input("ENTER AGE: "))
if income > 500000 and age > 18:
    print("eligible")
else:
    print("NOT eligible")

#6. Take two numbers and check if both are positive and their sum is less than 100.
n1 = int(input("ENTER FIRST NUMBER : "))
n2 = int(input("ENTER SECOND NUMBER : "))

if n1 > 0 and n2 > 0 and (n1 + n2) < 100:
    print("Both are positive and their sum is less than 100")
else:
    print("Condition not satisfied")

#7. Take a single digit (0–9) and print its word form (“Zero” to “Nine”).
words = ["Zero", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine"]
n = int(input("Enter a single digit (0-9): "))

if 0 <= n <= 9:
    print(words[n])
else:
    print("Invalid input! Please enter a digit between 0 and 9.")

# 8. Take a weekday number (1–7) and determine if it is a weekday or weekend.
day = int(input("Enter weekday number (1-7): "))

if day < 1 or day > 7:
    print("Invalid input! Please enter a number between 1 and 7.")
elif day <= 5:
    print("Weekday")
else:
    print("Weekend")

#9.Take electricity units consumed and calculate the bill as per slabs (using if-else)
units = float(input("Enter electricity units consumed: "))

if units < 0:
    print("Invalid input! Units cannot be negative.")
elif units <= 100:
    bill = units * 5
    print("Total bill: ₹", bill)
elif units <= 200:
    bill = (100 * 5) + ((units - 100) * 7)
    print("Total bill: ₹", bill)
else:
    bill = (100 * 5) + (100 * 7) + ((units - 200) * 10)
    print("Total bill: ₹", bill)

#10. take a password string and check basic rules (length ≥ 8 and contains at least one dgit
password = input("Enter your password: ")

has_digit = False
for ch in password:
    if ch.isdigit():
        has_digit = True
        break

if len(password) >= 8 and has_digit:
    print("Valid password")
else:
    print("Invalid password (must be at least 8 characters and contain a digit)")

#level 5 = Creative / Tricky Logical Scenarios.
#1. Take coordinates (x, y) and check if the point lies on the X-axis, Y-axis, or at the origin.
x = float(input("Enter x coordinates : "))
y = float(input("Enter y coordinates : "))
if x == 0 and y == 0:
    print("x and y coordinates are on origin ")
elif x == 0:
    print("coordinate on y axis")
elif y == 0:
    print("coordinate on x axis")
else:
    print("take other coordinates")

#2. Take three numbers and check if they can form a Pythagorean triplet.
a = int(input("ENTER FIRST NUMBER : "))
b = int(input("ENTER SECOND NUMBER : "))
c = int(input("ENTER THIRD NUMBER : "))

py_tr = sorted([a, b, c])  # fixed bracket order
x, y, z = py_tr              # unpack smallest, middle, largest

if x <= 0:                   # rejects 0 and negative numbers
    print("not a pythagorean triplet")
elif x * x + y * y == z * z:
    print("pythagorean triplet")
else:
    print("not a pythagorean triplet")

#3.Take day and month and check if it forms a valid calendar date (ignoring leap years).
day = int(input("Enter day: "))
month = int(input("Enter month: "))

if month < 1 or month > 12:
    print("Invalid date")
else:
    if month == 2:
        max_days = 28
    elif month in (4, 6, 9, 11):
        max_days = 30
    else:
        max_days = 31

    if 1 <= day <= max_days:
        print("Valid date")
    else:
        print("Invalid date")

#4. Take time (hours and minutes) and print the smaller angle between the hour and minute hands

#5.Take three numbers and check if they are in arithmetic progression
a = int(input("ENTER FIRST DIGIT : "))
b = int(input("ENTER SECOND DIGIT : "))
c = int(input("ENTER THIRD DIGIT : "))
arithmetic = sorted([a,b,c])
a,b,c = arithmetic 
if b - a == c -b:
    print("arithmetic progression ")
else:
    print("not an arithmetic progression ")

#6.Take three numbers and check if they are in geometric progression.
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

# Sort so input order doesn't matter (e.g., 18, 2, 6 -> 2, 6, 18)
nums = sorted([a, b, c])
a, b, c = nums

if a != 0 and b * b == a * c:
    print("Geometric Progression")
else:
    print("Not in Geometric Progression")

#7. Take a 3-digit number and check if the sum of the first and last digit equals the middle digit.
num = int(input("Enter a 3-digit number: "))

# Make sure it's actually a 3-digit number (100 to 999)
if 100 <= num <= 999:
    first = num // 100
    middle = (num // 10) % 10
    last = num % 10

    if first + last == middle:
        print("Yes, sum of first and last digit equals the middle digit")
    else:
        print("No, sum of first and last digit does not equal the middle digit")
else:
    print("Please enter a valid 3-digit number")

#8.Take an integer (1–9999) and check if the sum of its digits is greater than the product of its digits.

#9.Take two dates (day and month) and determine which one comes first in the calendar.
d1 = int(input("Enter first date's day: "))
m1 = int(input("Enter first date's month: "))

d2 = int(input("Enter second date's day: "))
m2 = int(input("Enter second date's month: "))

if (m1, d1) < (m2, d2):
    print("First date comes first")
elif (m2, d2) < (m1, d1):
    print("Second date comes first")
else:
    print("Both dates are the same")

#10. Take a year and print the corresponding century (e.g., “19th century”, “20th century”)
year = int(input("Enter a year: "))

if year <= 0:
    print("Please enter a valid positive year")
else:
    century = (year + 99) // 100

    # Determine the correct suffix (st, nd, rd, th)
    if 11 <= (century % 100) <= 13:
        suffix = "th"
    elif century % 10 == 1:
        suffix = "st"
    elif century % 10 == 2:
        suffix = "nd"
    elif century % 10 == 3:
        suffix = "rd"
    else:
        suffix = "th"

    print(f"{century}{suffix} century")
