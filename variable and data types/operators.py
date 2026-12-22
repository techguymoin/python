# Operators in Python
# Following are some common operators in python:
# 1. Arithmetic operators: +, -, *, / etc.
# 2. Assignment operators: =, +=, -= etc.
# 3. Comparison operators: ==, >, >=, <, != etc.
# 4. Logical operators: and, or, not.

#Arthemetic operators
a=10
b=10
c=a+b
print(c)
#Assignment operators
a=4-2
print(a)
b=6
b+=3#increment value of b by 3 and assign it to b
print(b)
b-=3#decrement value of b by 3 and assign it to b
print(b)
b*=3#multiply value of b by 3 and assign it to b
print(b)
b/=3#divide value of b by 3 and assign it to b
print(b)
#comparison operator 
a=10<5
print(a)
b=3!=2
print(b)
#logical operators
e=True or False
print(e)
f=False and True
print(f)
# Truth table of 'or' 
print("True or False is ", True or False)
print("True or True is ", True or True)
print("False or True is ", False or True)
print("False or False is ", False or False)

# Truth table of 'and' 
print("True and False is ", True and False)
print("True and True is ", True and True)
print("False and True is ", False and True)
print("False and False is ", False and False)

print(not(True))