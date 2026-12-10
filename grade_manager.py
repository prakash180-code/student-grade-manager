students = []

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
    print(f"Average: {average:.1f}")
    print(f"Highest: {highest:g}")
    print(f"Lowest:  {lowest:g}")
    print("=" * 42)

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

    if mark < 0 or mark > 100:
        print("Error: Marks must be between 0 and 100.")
        return

    students.append({
        "name": name,
        "mark": mark
    })

    print(f"{name} added successfully!")

def main():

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
