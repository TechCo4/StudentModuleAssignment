from student_module import Student, GraduateStudent

student1 = Student("Hassan Raza", 21, "U202", "Software Engineering", 78)
student1.display_student()

print()

# Create Graduate Student object
grad1 = GraduateStudent(
    "Ayesha Khan",
    26,
    "G550",
    "Data Science",
    88,
    "Deep Learning in Healthcare"
)

grad1.display_research()