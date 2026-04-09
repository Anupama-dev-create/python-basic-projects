class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def calculate_grade(self):
        if self.marks >= 90:
            return "A"
        elif self.marks >= 75:
            return "B"
        else:
            return "C"

class SchoolStudent(Student):
    def display(self):
        print("School Student:", self.name)
        print("Grade:", self.calculate_grade())

class CollegeStudent(Student):
    def display(self):
        print("College Student:", self.name)
        print("Grade:", self.calculate_grade())

name = input("Enter name: ")
marks = int(input("Enter marks: "))

print("1. School Student  2. College Student")
choice = input("Choose type: ")

if choice == "1":
    s = SchoolStudent(name, marks)

elif choice == "2":
    s = CollegeStudent(name, marks)

else:
    print("Invalid choice")
    exit()

s.display()