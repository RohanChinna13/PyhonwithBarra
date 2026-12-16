"""Exercises (write full programs, in lesson3.py)
Ask for name and age. Print Hi <name>, next year you will be <age+1>.
Ask for two numbers (use float). Print their sum, difference, product, and division, each with a label, like Sum: 12.5.
Ask for a rectangle’s length and width, then print its area and perimeter.
Ask for a temperature in Celsius and print it in Fahrenheit with 1 decimal place (F = C * 9/5 + 32).
Ask for a number of seconds and print it as hours, minutes and seconds. For 3725, the output is 1 h 2 m 5 s. Hint: use // and %.
Predict first: the user types 4, then 5."""

name = input()
age = int(input())
print(f"Hi {name}, next year you will be {age + 1}.")
num1 = float(input())
num2 = float(input())
print(f"Sum: {num1 + num2}")
print(f"Difference: {num1 - num2}")
print(f"Product: {num1 * num2}")
print(f"Division: {num1 / num2}")
len = int(input())
width = int(input())
area = len * width
print(area)
temp = float(input())
fahrenheit = temp * 9 / 5 + 32
print(f"{fahrenheit:.1f}")
seconds = int(input())
hours = seconds // 3600
minutes = (seconds % 3600) // 60
remaining_seconds = seconds % 60
print(f"{hours} h {minutes} m {remaining_seconds} s")