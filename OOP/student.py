class Student:
    def __init__(self, name, roll_no, marks):
        self.set_student(name, roll_no, marks) 
    def set_student(self, name, roll_no, marks):
        if not name.strip():
            raise ValueError("Name cannot be empty.")
        if not (1 <= roll_no <= 100):
            raise ValueError("Roll number must be between 1 and 100.")
        if marks < 0:
            raise ValueError("Marks cannot be negative.")
        self.__name = name
        self.__roll_no = roll_no
        self.__marks = marks
    def display(self):
        print(f"Name: {self.__name}")
        print(f"Roll No: {self.__roll_no}")
        print(f"Marks: {self.__marks}")
try:
    student1 = Student("Jharana", 5, 85)
    student1.display()
    student1.set_student("kyurisha", 10, 90)
    student1.display()
    student1.set_student("", 150, -5)  
except ValueError as e:
    print("Error:", e)
