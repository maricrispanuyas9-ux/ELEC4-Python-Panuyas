
# Full Name: MARICRIS PANUYAS
# Section: IV-BSIT C
# Activity: P5 - Student Information File System


from pathlib import Path

FILE_NAME = Path(__file__).parent / "students.txt"


# Load existing student records
def load_records():
    records = []

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            for line in file:
                if line.strip():
                    records.append(line.strip().split("|"))

    except FileNotFoundError:
        pass

    return records


# Save all student records
def save_records(records):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        for student in records:
            file.write("|".join(student) + "\n")


# Validate text input
def get_text(prompt):
    while True:
        value = input(prompt).strip()

        if value and "|" not in value:
            return value

        print("Invalid input. Please try again.")


# Validate general average
def get_average():
    while True:
        try:
            average = float(input("General Average: "))

            if 0 <= average <= 100:
                return f"{average:.2f}"

            print("Average must be between 0 and 100.")

        except ValueError:
            print("Invalid input. Please enter a number.")


# Add a new student
def add_student(records):
    print("\n--- ADD STUDENT ---")

    student_id = get_text("Student ID: ")

    for student in records:
        if student[0] == student_id:
            print("Student ID already exists.")
            return

    name = get_text("Full Name: ")
    section = get_text("Course/Section: ")
    average = get_average()

    student = [student_id, name, section, average]

    # Append the new record to the text file
    with open(FILE_NAME, "a", encoding="utf-8") as file:
        file.write("|".join(student) + "\n")

    records.append(student)

    print("Student record saved successfully!")


# Display one student
def display_student(student):
    print(f"Student ID: {student[0]}")
    print(f"Full Name: {student[1]}")
    print(f"Course/Section: {student[2]}")
    print(f"General Average: {student[3]}")
    print("-" * 45)


# Display all students
def display_all(records):
    print("\n--- ALL STUDENT RECORDS ---")

    if not records:
        print("No student records found.")
        return

    for student in records:
        display_student(student)

    print(f"Total Students: {len(records)}")


# Search student by ID
def search_student(records):
    print("\n--- SEARCH STUDENT ---")

    student_id = input("Enter Student ID: ").strip()

    for student in records:
        if student[0] == student_id:
            print("Student found!")
            display_student(student)
            return

    print("Student not found.")


# Update existing student information
def update_student(records):
    print("\n--- UPDATE STUDENT ---")

    student_id = input("Enter Student ID: ").strip()

    for student in records:
        if student[0] == student_id:
            print("\nCurrent Information:")
            display_student(student)

            print("Enter New Information:")

            student[1] = get_text("New Full Name: ")
            student[2] = get_text("New Course/Section: ")
            student[3] = get_average()

            save_records(records)

            print("Student record updated successfully!")
            return

    print("Student not found.")


# Main program
def main():
    records = load_records()

    while True:
        print("\n" + "=" * 45)
        print("    STUDENT INFORMATION FILE SYSTEM")
        print("=" * 45)
        print("Name: MARICRIS PANUYAS")
        print("Section: IV-BSIT C")
        print("Activity: P5")
        print("=" * 45)
        print(f"Total Records: {len(records)}")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Exit")
        print("=" * 45)

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student(records)

        elif choice == "2":
            display_all(records)

        elif choice == "3":
            search_student(records)

        elif choice == "4":
            update_student(records)

        elif choice == "5":
            print("Thank you for using the program!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
