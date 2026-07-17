
class EncapsulatedStudent:
    def __init__(self, name, age, grade):
        self.name = name
        self.__age = age  # Private attribute (Encapsulation)
        self.grade = grade

    # Getter
    def get_age(self):
        return self.__age

    # Setter
    def set_age(self, age):
        if age > 0:
            self.__age = age
        else:
            print("Error: Age must be positive!")

    def display_info(self):
        return f"Name: {self.name}, Age: {self.__age}, Grade: {self.grade}"

# --- Test ---
if __name__ == "__main__":
    student = EncapsulatedStudent("Charlie", 16, "A")
    student.set_age(17)
    print("Age via Getter:", student.get_age())
    print(student.display_info())