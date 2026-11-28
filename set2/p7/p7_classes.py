
# Full Name: MARICRIS PANUYAS
# Section: IV-BSIT C
# Activity: P7 - Student Management System with Classes



# Student class
class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.__grade = 0
        self.set_grade(grade)

    # Getter method
    def get_grade(self):
        return self.__grade

    # Setter method with validation
    def set_grade(self, grade):
        if isinstance(grade, (int, float)) and 0 <= grade <= 100:
            self.__grade = grade
            return True

        print("Invalid grade. Grade must be from 0 to 100.")
        return False

    # Update student information
    def update_information(self, name, grade):
        if self.set_grade(grade):
            self.name = name
            print("Student information updated successfully!")

    # Display student information
    def display_information(self):
        print(f"Student ID: {self.student_id}")
        print(f"Full Name: {self.name}")
        print(f"Grade: {self.get_grade():.2f}")
        print("-" * 40)


# Subject class
class Subject:
    def __init__(self, subject_code, subject_name):
        self.subject_code = subject_code
        self.subject_name = subject_name

    def display_subject(self):
        print(f"Subject Code: {self.subject_code}")
        print(f"Subject Name: {self.subject_name}")


# Section class
class Section:
    def __init__(self, section_name, subject):
        self.section_name = section_name
        self.subject = subject
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_students(self):
        print(f"Section: {self.section_name}")
        self.subject.display_subject()
        print("-" * 40)

        for student in self.students:
            student.display_information()

        print(f"Total Students: {len(self.students)}")


# Main program
def main():
    print("=" * 45)
    print("       STUDENT MANAGEMENT SYSTEM")
    print("=" * 45)
    print("Name: MARICRIS PANUYAS")
    print("Section: IV-BSIT C")
    print("Activity: P7")
    print("=" * 45)

    # Create subject and section objects
    subject = Subject("ELEC 4", "Python Programming")
    section = Section("IV-BSIT C", subject)

    # Create three student objects
    student1 = Student("2026-001", "Angela Reyes", 92)
    student2 = Student("2026-002", "Maria Cruz", 88)
    student3 = Student("2026-003", "Juan Santos", 85)

    # Add students to the section
    section.add_student(student1)
    section.add_student(student2)
    section.add_student(student3)

    print("\n--- ORIGINAL STUDENT RECORDS ---")
    section.display_students()

    # Update one student
    print("\n--- UPDATE STUDENT INFORMATION ---")
    student1.update_information("Angela Reyes", 98)

    # Test invalid grade
    print("\n--- INVALID GRADE TEST ---")
    student1.set_grade(105)

    # Display updated records
    print("\n--- UPDATED STUDENT RECORDS ---")
    section.display_students()


if __name__ == "__main__":
    main()
