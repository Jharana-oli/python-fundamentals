students = {}
while True:
    print("\nA. Add student")
    print("B. Update marks")
    print("C. Search student")
    print("D. Display all students")
    print("E. Exit")
    choice = input("Enter your choice: ").upper()
    if choice == 'A':
        name = input("Enter student name: ")
        marks = int(input("Enter marks: "))
        students[name] = marks
        print("Student added")
    elif choice == 'B':
        name = input("Enter student name: ")
        if name in students:
            students[name] = int(input("Enter new marks: "))
            print("Marks updated")
        else:
            print("Student not found")
    elif choice == 'C':
        name = input("Enter student name: ")
        if name in students:
            print("Marks:", students[name])
        else:
            print("Student not found")
    elif choice == 'D':
        print("Students and marks:")
        for name, marks in students.items():
            print(name, ":", marks)
    elif choice == 'E':
        break
    else:
        print("Invalid choice")
