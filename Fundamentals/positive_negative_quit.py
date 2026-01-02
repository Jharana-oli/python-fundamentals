while True:
    value = input("Enter a number (or type Quit to stop): ")
    if value == "Quit":
        print("Program ended.")
        break
    num = float(value)
    if num > 0:
        print("Positive number")
    elif num < 0:
        print("Negative number")
    else:
        print("Zero")
