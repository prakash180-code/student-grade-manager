
import csv
from pathlib import Path

# CSV file stored in the same folder as this Python file
CSV_FILE = Path(__file__).with_name("students.csv")

students = []


# 1. Load existing students from CSV
def load_students():

    if not CSV_FILE.exists():
        print("No previous student records found. Starting fresh.")
        return

    try:
        with CSV_FILE.open("r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                try:
                    name = row["name"].strip()
                    mark = float(row["mark"])

                    if name and 0 <= mark <= 100:
                        students.append({
                            "name": name,
                            "mark": mark
                        })

                except (ValueError, KeyError, TypeError):
                    print(f"Skipping an invalid CSV record: {row}")

        print(f"{len(students)} student record(s) loaded successfully.")

    except OSError as error:
        print(f"Error loading student records: {error}")


# 2. Save students to CSV
def save_students():

    try:
        with CSV_FILE.open("w", newline="", encoding="utf-8") as file:
            fieldnames = ["name", "mark"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)

            writer.writeheader()
            writer.writerows(students)

        return True

    except OSError as error:
        print(f"Error saving student records: {error}")
        return False


# 3. Calculate student grade
def get_grade(mark):

    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


# 4. Add a new student
def add_student():

    name = input("Enter student name: ").strip()

    if not name:
        print("Error: Name cannot be empty.")
        return

    try:
        mark = float(input("Enter student mark: "))

    except ValueError:
        print("Error: Please enter a valid number.")
        return

    if not 0 <= mark <= 100:
        print("Error: Marks must be between 0 and 100.")
        return

    student = {
        "name": name,
        "mark": mark
    }

    students.append(student)

    if save_students():
        print(f"{name} added and saved successfully!")
    else:
        students.pop()
        print("Student was not added because saving failed.")


# 5. Display student results
def show_results():

    if not students:
        print("\nNo student records available.")
        return

    print("\n" + "=" * 42)
    print(f"{'Name':<20}{'Mark':>10}{'Grade':>10}")
    print("-" * 42)

    for student in students:
        grade = get_grade(student["mark"])

        print(
            f"{student['name']:<20}"
            f"{student['mark']:>10.1f}"
            f"{grade:>10}"
        )

    marks = [student["mark"] for student in students]

    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    print("-" * 42)
    print(f"Total students: {len(students)}")
    print(f"Average: {average:.1f}")
    print(f"Highest: {highest:g}")
    print(f"Lowest:  {lowest:g}")
    print("=" * 42)


# 6. Main menu
def main():

    # Load saved records when application starts
    load_students()

    while True:

        print("\n===== STUDENT GRADE MANAGER =====")
        print("1. Add Student")
        print("2. Show Results")
        print("3. Quit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            show_results()

        elif choice == "3":
            print("Thank you! Program closed.")
            break

        else:
            print("Invalid choice. Please select 1, 2 or 3.")


if __name__ == "__main__":
    main()
