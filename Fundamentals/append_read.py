filename = "Fundamentals\logs.txt"
with open(filename, "a") as f:
    f.write("Program run successfully\n")

with open(filename, "r") as f:
    print("Log entries:")
    lines = f.readlines()
    if lines:
        for line in lines:
            print(line.strip())
    else:
        print("No logs found.")
