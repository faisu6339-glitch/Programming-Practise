
#-------------------------------------------------------------------------------------------------#
                                                    # Level 1 (lists)
#--------------------------------------------------------------------------------------------------##1. Create a list of 5 integers and print it

list=([5,6,7,8,9,10])
print(list)

#2 Take 5 numbers from user and store them in a list
num_list=[]
for i in range(5):
    num=int(input("Enter number:"))
    num_list.append(num)
print("The numbers in the list are:",num_list)

##3 Find the sum of all elements in a lsit
list1=([5,7,12,7,8,9,4,9,4])
sum=0
for i in list1:
    sum=sum+i
print("Sum is:",sum)

#4 Find the maximum number in a list
list2=([45,78,12,89,23,67,90,34])

for i in list2:
    max_num=max(list2)
print("Maximum number is:",max_num)

#5 Find the minimum number in a list
list3=([34,67,23,89,12,90,45,78])

for i in list3:
    min_num=min(list3)
print("Minimum number is:",min_num)

#6 Create a list of first 10 natural numbers and print it in reverse order
list4=([1,2,3,4,5,6,7,8,9,10])
list4.reverse()
print("List in reverse order is:",list4)

#7 Count the number of even and odd numbers in a list of integers
list5=([12,45,23,78,34,67,89,90,11,10.12])

even_num=0
for i in list5:
    if i%2==0:
        even_num+=1
odd_num=len(list5)-even_num
print("Number of even numbers:",even_num)
print("Number of odd numbers:",odd_num)

#8 Create a list of squares of first 10 natural numbers
squares=[]
for i in range(1,11):
    squares.append(i**2)
print("List of squares of first 10 natural numbers:",squares)

# Sort a list of integers in ascending order

list6=([45,23,67,12,89,34,90,78])
list6.sort()
print("List in ascending order is:",list6)

#10 Sort a list of integers in descending order
list7=([45,23,67,12,89,34,90,78])
list7.sort(reverse=True)
print("List in descending order is:",list7)

#11 Check if a given number is present in a list or not
list8=([12,45,23,78,34,67,89,90])
num=int(input("Enter a number"))

if num in list8:
    print("Yes")
else:
    print("No")



#-------------------------------------------------------------------------------------------------#
                                                    # Level 2 (Tuples)
#--------------------------------------------------------------------------------------------------#
#1 Create a tuple of 5 elements and print it
tuple1=(5,10,15,20,25)
print("Tuple is:",tuple1)

#2 Take 5 elements from user and store them in a tuple
elements=[]
for i in range(1,6):
    num=int(input("Enter numbers"))
    elements.append(num)
    print("Elements",elements)

#3 Find the length of a tuple
tuple2=(12,34,56,78,90,23,45)
length=len(tuple2)
print("Length of tuple is:",length)

#4 Find the maximum and minimum element in a tuple
tuple3=(45,23,67,12,89,34,90,78)
max_element=max(tuple3)
min_element=min(tuple3)
print("Maximum element is:",max_element)
print("Minimum element is:",min_element)

#5 Convert a tuple to a list
tuple4=(1,2,3,4,5)
list_from_tuple=list(tuple4)
print("List from tuple is:",list_from_tuple)

#6 Convert a list to a tuple
list1=[10,20,30,40,50]
tuple_from_list=tuple(list1)
print("Tuple from list is:",tuple_from_list)

#7 Check if an element is present in a tuple or not
tuple5=(12,34,56,78,90,23,45)
num=int(input("Enter a number:"))
if num in tuple5:
    print("Yes")
else:
    print("No")

#8 Count the number of occurrences of an element in a tuple
tuple6=(1,2,3,4,2,5,2,6,2)
num=int(input("Enter a number:"))
count=tuple6.count(num)
print("Number of occurrences of",num,"is:",count)

#9 Create a tuple of first 10 natural numbers
tuple7=tuple(range(1,11))
print("Tuple of first 10 natural numbers is:",tuple7)

#10 Find the sum of all elements in a tuple
tuple8=(5,10,15,20,25)
sum=0
for i in tuple8:
    sum=sum+i
print("Sum of all elements in tuple is:",sum)

#11 Find the average of elements in a tuple
tuple9=(10,20,30,40,50)
sum=0
for i in tuple9:
    sum=sum+i
average=sum/len(tuple9)
print("Average of elements in tuple is:",average)


#-------------------------------------------------------------------------------------------------#
                                                    # Level 3 (Functions)
#--------------------------------------------------------------------------------------------------#
#1 Write a function to find the factorial of a number

def factorial(n):
    if n==0 or n==1:
        return 1
    else:
        return n*factorial(n-1)
num=int(input("Enter a number:"))
result=factorial(num)
print("Factorial of",num,"is:",result)

# Without Functions
num=int(input("Enter a number:"))
factorial=1
for i in range(1,num+1):
    factorial=factorial*i
print("Factorial of",num,"is:",factorial)

#2 Write a function to check if a number is prime or not   
def is_prime(n):
    if n<=1:
        return False
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            return False
    return True
num=int(input("Enter a number:"))
if is_prime(num):
    print(num,"is a prime number")
else:
    print(num,"is not a prime number")

# Without Functions
num=int(input("Enter a number:"))
if num>1:
    for i in range(2,int(num**0.5)+1):
        if num%i==0:
            print(num,"is not a prime number")
            break
    else:
        print(num,"is a prime number")
else:
    print(num,"is not a prime number")

# 3 Add two numbers using a function
def add(a,b):
   return a+b
a=int(input("Enter the value of a:"))
b=int(input("Enter the value of b:"))

result=add(a,b)
print("Result",result)

#4 Maximum of two numbers using a function
def maximum(a,b):
    if a>b:
        return a
    else:
        return b
a=int(input("Enter the value of a:"))
b=int(input("Enter the value of b:"))
result=maximum(a,b)
print("Maximum is:",result)

#5 Minimum of two numbers using a function
def minimum(a,b):
    if a<b:
        return a
    else:
        return b
a=int(input("Enter the value of a:"))
b=int(input("Enter the value of b:"))
result=minimum(a,b)
print("Minimum is:",result)

#6 Write a function to calculate the square of a number
def square(n):
    return n**2
num=int(input("Enter a number:"))
result=square(num)
print("Square of",num,"is:",result)

#7 Write a function to calculate the cube of a number
def cube(n):
    return n**3
num=int(input("Enter a number:"))
result=cube(num)
print("Cube of",num,"is:",result)

#8 Write a function to check if a number is even or odd
def is_even(n):
    if n%2==0:
        return True
    else:
        return False
num=int(input("Enter a number:"))
if is_even(num):
    print(num,"is even")
else:
    print(num,"is odd")



#-------------------------------------------------------------------------------------------------#
                                                    # THE END #
#--------------------------------------------------------------------------------------------------#