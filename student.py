
class Student:
    def __init__(self, name, roll):     # constructor
        self.name = name                # attributes
        self.roll = roll
        self.courses = []

    def enroll(self, course):           # method
        self.courses.append(course)

    def info(self):
        return f"{self.roll}: {self.name} → {self.courses}"


s1 = Student("Ayesha", 101)             # object 1
s2 = Student("Hamza", 102)              # object 2

s1.enroll("Python")
s1.enroll("FastAPI")

print(s1.info())
print(s2.info())
