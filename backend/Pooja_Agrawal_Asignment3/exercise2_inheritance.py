from exercise1_class_creation import Student

class HighSchoolStudent(Student):
    def __init__(self, name, age, grade, grade_level):
        super().__init__(name, age, grade)
        self.grade_level = grade_level

    # Overriding display_info
    def display_info(self):
        return f"Name: {self.name}, Age: {self.age}, Grade: {self.grade}, Grade Level: {self.grade_level}"

# --- Test ---
if __name__ == "__main__":
    hs_student = HighSchoolStudent("Bob", 17, "B", "Sophomore")
    print(hs_student.display_info())