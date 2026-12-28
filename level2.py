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

    
