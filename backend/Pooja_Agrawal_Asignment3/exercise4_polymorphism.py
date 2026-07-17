from exercise1_class_creation import Student
from exercise2_inheritance import HighSchoolStudent

# Polymorphic function
def print_student_info(student_obj):
    print(student_obj.display_info())

# --- Test ---
if __name__ == "__main__":
    student1 = Student("Dave", 14, "C")
    student2 = HighSchoolStudent("Emily", 18, "A", "Senior")
    
    print_student_info(student1)
    print_student_info(student2)