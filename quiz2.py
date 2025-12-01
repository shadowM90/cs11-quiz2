# quiz2.py
# Simple program for addition or subtraction using two functions.


def add(x, y):
    return x + y


def subtract(x, y):
    return x - y


print("Choose an operation:")
print("1. Add")
print("2. Subtract")


choice = input("Enter 1 or 2: ")


num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))


if choice == "1":
    answer = add(num1, num2)
    print("The result is:", answer)
elif choice == "2":
    answer = subtract(num1, num2)
    print("The result is:", answer)
else:
    print("Invalid choice.")