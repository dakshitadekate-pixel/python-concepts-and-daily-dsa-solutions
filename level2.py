#PHASE 2 — LOOPING & PATTERNS (ITERATION & FLOW)
# Level 1: Basic Looping (Introductory)
#1. Print numbers from 1 to 10.
for i in range(1,11):
    print(i)

#2. Print all even numbers between 1 and 100.
for i in range(2,102,2):
    print(i)

#3. Print all odd numbers between 1 and 100
for i in range(1,100,2):
    print(i)

#4. Print numbers from 10 down to 1.
for i in range(10,0,-1):
    print(i)

#5.Print the table of a given number (n × 1 to n × 10)
n = int(input("ENTER A DIGIT : "))
for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")
    
#6. . Print the sum of first n natural numbers
n = int(input("ENTER A NATURAL NUMBER: "))
total = 0
for i in range(1, n + 1):
    total += i
print(total)

#7.Print the sum of all even numbers up to n
n = int(input("ENTER A NUMBER : "))
total = 0
for i in range(2, n + 1, 2):
    total += i
print(total)

#8.Print the sum of all odd numbers up to n
n = int(input("ENTER NUMBER : "))
total = 0
for i in range(1,n+1,2):
    total += i
print(total)

#9.Print the factorial of a given number
n = int(input("ENTER A NUMBER : "))
factorial = 1
for i in range(1, n + 1):
    factorial *= i
print(factorial)

#10. Print the product of digits of a given number.
n = int(input("ENTER NUMBER : "))
product = 1
for i in range(1,n+1):
    product *= n
print(product)

#Level 2: Number-based Looping Logic
#1. Count the number of digits in a given number
n = abs(int(input("ENTER NUMBER : ))
if n == 0:
    digit = 1
else:
    digit = 0
    while n > 0:
        digit += 1
        n // 10
print(digit)

#2. Print the reverse of a given number
n = abs(int(input("ENTER NUMBER : ")))
rev = 0
while n > 0:
    digit = n % 10
    rev = rev * 10 + digit
    n //= 10
print(rev)

#3.Check if a number is a palindrome
n = abs(int(input("ENTER NUMBER : ")))
original = n
rev = 0

while n > 0:
    digit = n % 10
    rev = rev * 10 + digit
    n //= 10

if original == rev:
    print("Palindrome")
else:
    print("Not Palindrome")

#4.Find the sum of digits of a number.
n = int(input("ENTER NUMBER : "))
total = 0
while n > 0:
    digit = n % 10:
    total += digit 
    n //= 10
print(total)

#5. Check if a number is an Armstrong number.
n = abs(int(input("ENTER NUMBER : ")))
original = n
power = len(str(n))
total = 0

while n > 0:
    digit = n % 10
    total += digit ** power
    n //= 10

if original == total:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")

#6. Check if a number is a perfect number.
n = int(input("ENTER NUMBER : "))
total = 0

if n <= 0:
    print("Not a Perfect Number")
else:
    for i in range(1, n):
        if n % i == 0:
            total += i

    if total == n:
        print("Perfect Number")
    else:
        print("Not a Perfect Number")

#7. Print all prime numbers between 1 and 100.
for num in range(2,101):
    is_prime = True 
    for i in range(2,int(num**0.5)+1):
        if num % i == 0:
            is_prime = False 
            break 
        if is_prime :
            print(num, end = " ")

#8.check if number is prime or not 
num = int(input("ENTER NUMBER : "))

if num <= 1:
    print("not a prime number")
else:
    is_prime = True
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            is_prime = False
            break

    if is_prime:
        print("prime number")
    else:
        print("not a prime number")

#9. Print Fibonacci series up to n terms.
n = int(input("ENTER NUMBER : "))
a,b = 0,1
if n < 0:
    print("TAKE A POSITIVE NUMBER ")
else:
    for_in range(n):
        print(a,end=" ")
        a,b = b,a+b

#10.print sum of first n terms of Fibonacci series.
n = int(input("Enter number of terms: "))
a, b = 0, 1
total = 0
if n <= 0:
    print("Please enter a positive integer.")
else:
    for _ in range(n):
        print(a, end=" ")
        total += a
        a, b = b, a + b
    print()
    print("Sum:", total)

# Level 3: Mathematical & Logical Patterns
#1. Print the squares of numbers from 1 to n.
n = abs(int(input("ENTER NUMBER : ")))
for i in range(1,n+1):
        square = i*i
        print(square)

#2.  Print cubes of numbers from 1 to n.
n = abs(int(input("ENTER CUBE ")))
for i in range(1,n+1):
    cube = i*i*i
    print(cube,end = " ")

#3.Print all numbers between a and b divisible by 7
a = int(input("ENTER FIRST NUMBER : "))
b = int(input("ENTER SECOND NUMBER : "))
for i in range(a, b + 1):
    if i % 7 == 0:
        print(i, end=" ")

#4. Find HCF (GCD) of two numbers using loops.
a = abs(int(input("ENTER 1ST NUMBER : ")))
b = abs(int(input("ENTER 2ND NUMBER : ")))
hcf = 1
for i in range(1, min(a, b) + 1):
    if a % i == 0 and b % i == 0:
        hcf = i
print("HCF:", hcf)

#5. Find LCM of two numbers using loops
a = abs(int(input("ENTER 1ST NUMBER : ")))
b = abs(int(input("ENTER 2ND NUMBER : ")))
lcm = max(a, b)
while True:
    if lcm % a == 0 and lcm % b == 0:
        break
    lcm += 1
print("LCM is:", lcm)

#6.Print all factors of a given number
n = abs(int(input("ENTER NUMBER : ")))

for i in range(1, n + 1):
    if n % i == 0:
        print(i, end=" ")

#7. Find the sum of all factors of a number.
n = abs(int(input("ENTER NUMBER : ")))
total = 0
for i in range(1, n + 1):
    if n % i == 0:
        total += i
print("Sum of factors:", total)

#8. Check if a number is a strong number (sum of factorials of digits = number)
n = int(input("ENTER DIGITS : "))
original = n
total = 0
while n > 0 :
    digit = n% 10:
    fact = 1
    for i in range(1,n+1):
        fact *= i
        total += fact 
        n//10
if total == original and original > 0:
    print(original, "is a Strong Number")
else:
    print(original, "is NOT a Strong Number")

#9.Print first n terms of an arithmetic progression (a, d)
a = int(input("ENTER FIRST TERM (a) : "))
d = int(input("ENTER COMMON DIFFERENCE (d) : "))
n = int(input("ENTER NUMBER OF TERMS (n) : "))
term = a 
for i in range(an):
    print(term, end = "")
    term += d

#10.Print first n terms of a geometric progression (a, r)
a = int(input("ENTER FIRST TERM (a) : "))
r = int(input("ENTER COMMON RATIO (r) : "))
n = int(input("ENTER NUMBER OF TERMS (n) : "))
term = a
for i in range(n):
    print(term, end=" ")
    term *= r

















