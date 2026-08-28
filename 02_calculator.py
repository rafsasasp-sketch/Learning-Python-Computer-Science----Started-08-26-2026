number_1 = float(input("First number: "))
number_2 = float(input("Second number: "))

operation = input("Choose your operation: addition, subtraction, multiplication, division: ")

if operation == "addition":
    print("Result:", number_1 + number_2)

elif operation == "subtraction":
    print("Result:", number_1 - number_2)

elif operation == "multiplication":
    print("Result:", number_1 * number_2)

elif operation == "division":
    print("Result:", number_1 / number_2)

else:
    print("Invalid operation")
