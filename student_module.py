class Person:
    def __init__(self, full_name, age):
        self.full_name = full_name
        self.age = age

    def display_info(self):
        print("Name:", self.full_name)
        print("Age:", self.age)


class Student(Person):
    def __init__(self, full_name, age, student_id, program, marks):
        super().__init__(full_name, age)
        self.student_id = student_id
        self.program = program
        self.marks = marks

    def calculate_grade(self):
        if self.marks >= 85:
            return "A"
        elif self.marks >= 70:
            return "B"
        elif self.marks >= 60:
            return "C"
        elif self.marks >= 50:
            return "D"
        else:
            return "F"

    def display_student(self):
        print("----- Student Details -----")
        self.display_info()
        print("Student ID:", self.student_id)
        print("Program:", self.program)
        print("Marks:", self.marks)
        print("Grade:", self.calculate_grade())


class GraduateStudent(Student):
    def __init__(self, full_name, age, student_id, program, marks, research_topic):
        super().__init__(full_name, age, student_id, program, marks)
        self.research_topic = research_topic

    def display_research(self):
        print("----- Graduate Student -----")
        self.display_student()
        print("Research Topic:", self.research_topic)