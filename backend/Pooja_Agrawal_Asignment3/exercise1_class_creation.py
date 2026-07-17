class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade

    def display_info(self):
        return f"Name: {self.name}, Age: {self.age}, Grade: {self.grade}"

# --- Test ---
if __name__ == "__main__":
    student = Student("Alice", 15, "A")
    print(student.display_info())