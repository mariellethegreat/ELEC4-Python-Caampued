# Name: Marielle Caampued
# Section: IV-BSIT A
# Activity: P7 - Student Management System with Classes
# Date: December 6, 2026

# A simple school system with three classes: Student, Subject, and Section.


class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.__grade = 0          # private attribute (two underscores)
        self.set_grade(grade)     # use the method so the grade is checked

    def get_grade(self):
        """Read the private grade."""
        return self.__grade

    def set_grade(self, new_grade):
        """Change the private grade. Rejects anything that is not a number from 0 to 100."""
        if isinstance(new_grade, (int, float)) and 0 <= new_grade <= 100:
            self.__grade = new_grade
            return True
        return False

    def update_name(self, new_name):
        self.name = new_name

    def display_info(self):
        print(self.student_id, "|", self.name, "| Grade:", self.__grade)


class Subject:
    def __init__(self, code, title, units):
        self.code = code
        self.title = title
        self.units = units

    def display_info(self):
        print(self.code, "-", self.title, "(" + str(self.units) + " units)")


class Section:
    def __init__(self, section_name, subject):
        self.section_name = section_name
        self.subject = subject    # a Subject object
        self.students = []        # a list that will hold Student objects

    def add_student(self, student):
        self.students.append(student)

    def class_average(self):
        total = 0
        for student in self.students:
            total += student.get_grade()
        return total / len(self.students)

    def list_students(self):
        print("Section:", self.section_name)
        print("Subject:", end=" ")
        self.subject.display_info()
        print("Students:")
        for student in self.students:
            print("  ", end="")
            student.display_info()
        print("Total students:", len(self.students))
        print("Class average:", round(self.class_average(), 2))


# ----- Demo -----
print("=== Creating objects ===")
subject = Subject("IT401", "Advanced Programming", 3)
section = Section("IV-BSIT A", subject)

student1 = Student("2024-001", "Juan Cruz", 88)
student2 = Student("2024-002", "Ana Reyes", 92.5)
student3 = Student("2024-003", "Bob Santos", 79)

section.add_student(student1)
section.add_student(student2)
section.add_student(student3)
print("Created 3 students and added them to the section.")

print("\n=== Before updating ===")
section.list_students()

print("\n=== Updating Bob Santos ===")
student3.update_name("Roberto Santos")
print("Name changed to:", student3.name)
if student3.set_grade(85):
    print("Grade changed to:", student3.get_grade())

print("\n=== Trying invalid grades ===")
for bad_grade in [150, -5, "abc"]:
    if student1.set_grade(bad_grade):
        print(bad_grade, "was accepted")
    else:
        print(repr(bad_grade), "was rejected. Grade is still", student1.get_grade())

print("\n=== Trying to reach the private grade directly ===")
try:
    print(student1.__grade)
except AttributeError:
    print("Error: __grade is private. Use get_grade() instead.")

print("\n=== After updating ===")
section.list_students()

# A private attribute (like __grade) cannot be accessed directly from outside the class.
# That is why Student has get_grade() to read it and set_grade() to change it, and
# set_grade() rejects invalid values so the grade can never be set to something like 150.