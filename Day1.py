# Level 1 – Input / Output

# 1 Square of a number
num = int(input("Enter a number: "))
print("Square of the number is", num*num)

# 2 Age
age=int(input("Enter your age: "))
print("You are old",age,"years")

# 3 Cube of a number
cube = int(input("Enter a number: "))
print("Cube of the number is", cube*cube*cube)

#Level 2 – if-else

# 4 Positive or Negative
a=int(input("Enter a number: "))

if a >0:
    print("The number is positive")
elif a<0:
    print("The number is negative")
else:
    print("The number is zero")

# 5 Even or Odd
num1=int(input("Enter a number: "))

if num1 % 2==0:
    print("The number is even")
else:
    print("The number is odd")

# 6 Largest of three numbers
x=int(input("Enter first number: "))
y=int(input("Enter second number: "))
z=int(input("Enter third number: "))

if x >= y and x >= z:
    largest = x
elif y >= x and y >= z:
    largest = y
else:
    largest = z
print("The largest number is", largest)

# 7 Take Marks and pass or fail
marks=int(input("Enter your marks: ")) 

if marks >= 40:
    print("You have passed")
else:
    print("You have failed")

# 8 Vowel or Consonant
char=input("Enter a character: ").lower()

if char in 'aeiou':
    print("The character is a vowel")
else:
    print("The character is a consonant")


# Level 3 – Loops

# 9 Print numbers from 1 to N
N=int(input("Enter a number: "))
for i in range(1, N+1):
    print(i)

# 0 Print even numbers from 1 to 50
for i in range(2, 51, 2):
    print(i)

# 11 Print odd numbers from 1 to 50
for i in range(1, 51, 2):
    print(i)

# 12 Sum of first N natural numbers
N=int(input("Enter a number: "))
sum_n = 0
for i in range(1, N+1):
    sum_n += i
print("Sum of first", N, "natural numbers is", sum_n)

# 13 Factorial of a number
num2=int(input("Enter a number: "))
factorial = 1
for i in range(1, num2+1):
    factorial *= i
print("Factorial of", num2, "is", factorial)

# 14 Print multiplication table of a number
table=int(input("Enter a number: "))

for i in range(1, 11):
    print(table, "x", i, "=", table*i)

print("End of the program")