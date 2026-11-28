
# Full Name: MARICRIS PANUYAS
# Section: IV-BSIT C
# Activity: P8 - Inheritance and Polymorphism



# Parent class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"My name is {self.name}.")
        print(f"I am {self.age} years old.")


# Child class: Student
class Student(Person):
    def __init__(self, name, age, course, year_level):
        super().__init__(name, age)
        self.course = course
        self.year_level = year_level

    # Method overriding
    def introduce(self):
        print("Role: Student")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Course: {self.course}")
        print(f"Year Level: {self.year_level}")
        print(f"I am studying {self.course}.")


# Child class: Teacher
class Teacher(Person):
    def __init__(self, name, age, subject, experience):
        super().__init__(name, age)
        self.subject = subject
        self.experience = experience

    # Method overriding
    def introduce(self):
        print("Role: Teacher")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Subject: {self.subject}")
        print(f"Teaching Experience: {self.experience} years")
        print(f"I am teaching {self.subject}.")


# Main program
def main():
    print("=" * 45)
    print("     INHERITANCE AND POLYMORPHISM")
    print("=" * 45)
    print("Name: MARICRIS PANUYAS")
    print("Section: IV-BSIT C")
    print("Activity: P8")
    print("=" * 45)

    # Create objects from different classes
    person = Person("Alex Reyes", 25)

    student = Student(
        "Angela Cruz",
        21,
        "BS Information Technology",
        "4th Year"
    )

    teacher = Teacher(
        "Daniel Santos",
        35,
        "Python Programming",
        10
    )

    # Store different objects in one list
    people = [person, student, teacher]

    # Demonstrate polymorphism
    print("\n--- POLYMORPHISM DEMONSTRATION ---")

    for individual in people:
        individual.introduce()
        print("-" * 45)


if __name__ == "__main__":
    main()


# Inheritance allows the Student and Teacher classes
# to reuse the name and age attributes of the Person class.
# Both child classes use super() to initialize these attributes.
# Polymorphism is demonstrated by calling the same introduce()
# method on different objects, producing different outputs.
# Method overriding allows each child class to provide
# its own version of the introduce() method.
