#1. Write a Python program to input a number and print the number of digits in it.

num = int(input("Enter a number: "))
digit_count = len(number := str(num))
print(f"The number of digits in {num} is {digit_count}.")  

#2.  Write a program to check whether a given character is a vowel or consonant.
char = input("Enter a character: ").lower()

if char in 'aeiou':
    print(f"{char} is a vowel.")
else:
    print(f"{char} is a consonant.")

#3. Write a program to convert temperature from Celsius to Fahrenheit.
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celsius * 9/5) + 32
print(f"{celsius}°C is equal to {fahrenheit}°F.")

#4. # Program to swap two numbers using a temporary variable

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# Swap logic
temp = a
a = b
b = temp

print("After swapping:")
print("a =", a)
print("b =", b)

#5. Write a program to count uppercase, lowercase, digits, and special characters in a string.
string = input("Enter a string: ")
uppercase=0
lowercase=0
digits=0
special_characters=0

for char in string:
    if char.isupper():
        uppercase += 1
    elif char.islower():
        lowercase += 1
    elif char.isdigit():
        digits += 1
    else:
        special_characters += 1
print("Uppercase letters:", uppercase)
print("Lowercase letters:", lowercase)
print("Digits:", digits)
print("Special characters:", special_characters)

#6. Write a program to generate all factors of a given number.
num = int(input("Enter a number: "))

print("Factors of", num, "are:")

for i in range(1, num + 1):
    if num % i == 0:
        print(i)


#7.  Write a program to find the transpose of a matrix.

# Input: matrix as a list of lists
rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

# Read matrix
matrix = []
print("Enter the elements row-wise:")
for i in range(rows):
    row = []
    for j in range(cols):
        element = int(input(f"Element [{i+1},{j+1}]: "))
        row.append(element)
    matrix.append(row)

# Transpose logic
transpose = []
for i in range(cols):
    row = []
    for j in range(rows):
        row.append(matrix[j][i])
    transpose.append(row)

# Display results
print("\nOriginal Matrix:")
for row in matrix:
    print(row)

print("\nTranspose Matrix:")
for row in transpose:
    print(row)

#8. Write a program to merge two lists and remove duplicates.
list1=([5,9,8,6,1,2])
list2=([5,9,1,44,25,3])

merged_list=list(set(list1+list2))
print(merged_list)


#9. Write a program to find the shortest word in a sentence.
sentence = input("Enter a sentence: ")
words = sentence.split()
shortest_word = min(words, key=len)
print("The shortest word is:", shortest_word)

# 10. # Program to implement a simple stack using list

stack = []  # empty stack

def push():
    element = input("Enter element to push: ")
    stack.append(element)
    print(element, "pushed into stack.")

def pop():
    if not stack:
        print("Stack is empty!")
    else:
        element = stack.pop()
        print("Popped element:", element)

def display():
    if not stack:
        print("Stack is empty!")
    else:
        print("Stack elements:", stack)

# Menu-driven program
while True:
    print("\nOptions: 1.Push  2.Pop  3.Display  4.Exit")
    choice = int(input("Enter your choice: "))

    if choice == 1:
        push()
    elif choice == 2:
        pop()
    elif choice == 3:
        display()
    elif choice == 4:
        print("Exiting program...")
        break
    else:
        print("Invalid choice! Please try again.")

# 11. Write a program to find the first repeating element in a list.
list1 = [10, 5, 3, 4, 3, 5, 6]
repeating_element = None
seen = set()
for element in list1:
    if element in seen:
        repeating_element = element
        break
    seen.add(element)
if repeating_element:
    print("First repeating element is:", repeating_element)
else:
    print("No repeating elements found.")

# 12. Write a program to generate all permutations of a string
from itertools import permutations

# Input string
s = input("Enter a string: ")

# Generate permutations
perm_list = permutations(s)

print("All permutations of the string are:")
for perm in perm_list:
    print("".join(perm))

# 13. Write a program to find the majority element in a list
list1 = [2, 2, 1, 1, 1, 2, 2]
majority_element = None
count_dict = {}
for element in list1:
    count_dict[element] = count_dict.get(element, 0) + 1
    if count_dict[element] > len(list1) // 2:
        majority_element = element
        break
if majority_element:
    print("Majority element is:", majority_element)
else:
    print("No majority element found.")

#14. Write a program to check whether a list is sorted or not.
def is_sorted(lst):
    return lst == sorted(lst)

numbers = [10, 20, 30, 25]
if is_sorted(numbers):
    print("The list is sorted.")
else:
    print("The list is not sorted.")

