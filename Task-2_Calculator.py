# Simple Calculator Program
# Task 2: Basic Arithmetic Operations

print("=========== Simple Calculator ===========")

# Input two numbers
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Display operation choices
print("\nChoose an operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")

choice = input("Enter your choice (1/2/3/4): ")

print("\n=========== Result ===========")

# Perform the selected operation
if choice == "1":
    print(f"{num1} + {num2} = {num1 + num2}")

elif choice == "2":
    print(f"{num1} - {num2} = {num1 - num2}")

elif choice == "3":
    print(f"{num1} * {num2} = {num1 * num2}")

elif choice == "4":
    if num2 == 0:
        print("Error: Division by zero is not allowed!")
    else:
        print(f"{num1} / {num2} = {num1 / num2}")

else:
    print("Invalid choice! Please select a valid operation.")
