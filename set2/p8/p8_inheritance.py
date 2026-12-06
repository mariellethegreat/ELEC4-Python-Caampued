# Name: Marielle Caampued
# Section: IV-BSIT A
# Activity: P8 - Inheritance and Polymorphism
# Date: December 6, 2026


# Parent class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print("Hello, my name is " + self.name + " and I am " + str(self.age) + " years old.")


# Child class 1: Student inherits from Person
class Student(Person):
    def __init__(self, name, age, course, grade):
        super().__init__(name, age)   # reuse the parent's __init__
        self.course = course
        self.grade = grade

    # Overrides introduce()
    def introduce(self):
        print("Hi, I'm " + self.name + ", " + str(self.age) + " years old. I study " + self.course + " and my grade is " + str(self.grade) + ".")


# Child class 2: Teacher inherits from Person
class Teacher(Person):
    def __init__(self, name, age, subject, years_teaching):
        super().__init__(name, age)
        self.subject = subject
        self.years_teaching = years_teaching

    # Overrides introduce()
    def introduce(self):
        print("Good day, I am Professor " + self.name + ". I teach " + self.subject + " and I have been teaching for " + str(self.years_teaching) + " years.")


# ----- Demo -----
person = Person("Maria Lopez", 40)
student = Student("Juan Cruz", 20, "BSIT", 88)
teacher = Teacher("Carlos Mendoza", 45, "Programming", 15)

print("=== Calling introduce() one by one ===")
person.introduce()
student.introduce()
teacher.introduce()

# Polymorphism: different objects in one list, same method call
print("\n=== Polymorphism: looping through one list ===")
people = [person, student, teacher, Student("Ana Reyes", 21, "BSCS", 92.5)]
for p in people:
    p.introduce()

# Inheritance: children can still use attributes from the parent
print("\n=== Inherited attributes ===")
print(student.name, "is a Student and also a Person:", isinstance(student, Person))
print(teacher.name, "is a Teacher and also a Person:", isinstance(teacher, Person))

# Inheritance is shown because Student and Teacher get name, age, and introduce() from Person,
# and they call super().__init__() so they do not repeat that code. Each child adds its own
# attributes, like course and grade for Student or subject and years_teaching for Teacher.
# Polymorphism is shown in the for loop: the list holds different kinds of objects, but
# p.introduce() works on every one of them, and each object runs its own version of introduce().