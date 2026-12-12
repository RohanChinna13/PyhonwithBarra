def division(a, b):
    print(a/b)

try:
    division(5, 2)
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
except NameError:
    print("Error: NameError occurred.")
except TypeError:
    print("Error: TypeError occurred.")




