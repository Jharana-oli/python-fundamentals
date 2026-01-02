with open("names.txt", "w") as f:
    for i in range(5):
        name = input("Enter name: ")
        f.write(name + "\n")
with open("names.txt", "r") as r:
    print("Names in file:")
    for line in r:
        print(line.strip())
