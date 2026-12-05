# Python Fundamentals - Assignment 1

# Q1. Input name and age
name = input("Enter your name: ")
age = input("Enter your age: ")

print(f"Hello {name}, you are {age} years old!")


# Q2. Arithmetic operations
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("Sum:", a + b)
print("Difference:", a - b)
print("Product:", a * b)

if b != 0:
    print("Quotient:", a / b)
else:
    print("Division by zero is not possible.")


# Q3. Convert two integers and one float into floats and calculate average

a = int(input("Enter first integer: "))
b = int(input("Enter second integer: "))
c = float(input("Enter a float: "))

a = float(a)
b = float(b)

average = (a + b + c) / 3

print("Average:", average)


# Q4. Convert a string into integer, float and string again

num = input("Enter a number: ")

integer_value = int(num)
float_value = float(num)
string_value = str(num)

print("Integer:", integer_value, type(integer_value))
print("Float:", float_value, type(float_value))
print("String:", string_value, type(string_value))


# Q5. Evaluate the expression using operator precedence

x = 10 + 3 * 2 ** 2

print("Result:", x)

# Explanation:
# First, exponentiation: 2 ** 2 = 4
# Second, multiplication: 3 * 4 = 12
# Third, addition: 10 + 12 = 22


# Q6. Swap values of two numbers

a = input("Enter first number: ")
b = input("Enter second number: ")

a, b = b, a

print("After swapping:")
print("First number:", a)
print("Second number:", b)


# Q7. Convert Celsius temperature into Fahrenheit

celsius = input("Enter temperature in Celsius: ")

celsius = float(celsius)

fahrenheit = (celsius * (9 / 5)) + 32

print("Temperature in Fahrenheit:", fahrenheit)


# Q8. Calculate the area of a circle

r = float(input("Enter radius: "))

area = 3.14 * r ** 2

print("Area of circle:", area)


# Q9. Calculate simple interest

P = float(input("Enter Principal: "))
R = float(input("Enter Rate: "))
T = float(input("Enter Time: "))

SI = (P * R * T) / 100

print("Simple Interest:", SI)


# Q10. Separate integer and fractional parts of a decimal number

num = float(input("Enter a decimal number: "))

integer_part = int(num)
fractional_part = num - integer_part

print("Integer part:", integer_part)
print("Fractional part: {:.2f}".format(fractional_part))
