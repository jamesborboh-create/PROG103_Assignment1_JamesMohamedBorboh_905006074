"""
Student Record Management Terminal System (SRMTS)
Course: PROG103 - Principles of Structured Programming
Student Name: JAMES MOHAMED BORBOH
Student ID: 905006074
SDG Alignment: SDG 4 - Quality Education
Description:
    A terminal-based application that allows a teacher/admin to add,
    view, search, update, and delete student records, and automatically
    calculates averages and grades using structured programming
    (functions, loops, and decision structures).
"""

# ---------------------- CONSTANTS ----------------------
PASS_MARK = 50          # Minimum mark to be considered a pass
MAX_SCORE = 100         # Maximum possible score per subject
SUBJECTS = ["Math", "English", "Science"]  # Fixed subjects for simplicity

# ---------------------- GLOBAL DATA ----------------------
students = []  # List of dictionaries -> each dictionary is one student record


# ---------------------- FUNCTIONS ----------------------

def display_menu():
    """Display the main menu to the user."""
    print("\n===== STUDENT RESULT MANAGEMENT TERMINAL SYSTEM =====")
    print("1. Add Student Record")
    print("2. View All Records")
    print("3. Search Student Record")
    print("4. Delete Student Record")
    print("5. Exit")
    print("=======================================================")


def get_valid_score(subject):
    """
    Prompt the user for a valid score between 0 and MAX_SCORE.
    Uses a loop to keep asking until valid input is given (input validation).
    """
    while True:
        try:
            score = float(input(f"Enter score for {subject} (0-{MAX_SCORE}): "))
            if 0 <= score <= MAX_SCORE:
                return score
            else:
                print(f"Invalid score. Must be between 0 and {MAX_SCORE}.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def calculate_average(scores):
    """Calculate and return the average of a list of scores."""
    total = sum(scores)
    average = total / len(scores)
    return average


def assign_grade(average):
    """
    Assign a letter grade based on the average score.
    Demonstrates decision structures (if / elif / else).
    """
    if average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= PASS_MARK:
        return "D"
    else:
        return "F"


def add_student():
    """Collect student details from the user and store them as a record."""
    student_id = input("Enter Student ID: ")
    name = input("Enter Student Name: ")

    scores = []
    for subject in SUBJECTS:          # Iteration (loop) over fixed subject list
        score = get_valid_score(subject)
        scores.append(score)

    average = calculate_average(scores)
    grade = assign_grade(average)

    # A dictionary represents one structured student record
    student_record = {
        "id": student_id,
        "name": name,
        "scores": scores,
        "average": average,
        "grade": grade
    }

    students.append(student_record)
    print(f"\nRecord for {name} added successfully!")


def view_students():
    """Display all student records in a clean, formatted table."""
    if not students:
        print("\nNo student records found.")
        return

    print("\n{:<10}{:<15}".format("ID", "Name"), end="")
    for subject in SUBJECTS:
        print(f"{subject:<10}", end="")
    print(f"{'Average':<10}{'Grade':<5}")
    print("-" * 70)

    for student in students:           # Loop through all records
        print("{:<10}{:<15}".format(student["id"], student["name"]), end="")
        for score in student["scores"]:
            print(f"{score:<10}", end="")
        print(f"{student['average']:<10.2f}{student['grade']:<5}")


def search_student():
    """Search for a student record by ID."""
    search_id = input("Enter Student ID to search: ")
    found = False

    for student in students:
        if student["id"] == search_id:      # Decision structure
            found = True
            print("\nRecord Found:")
            print(f"ID: {student['id']}")
            print(f"Name: {student['name']}")
            for subject, score in zip(SUBJECTS, student["scores"]):
                print(f"{subject}: {score}")
            print(f"Average: {student['average']:.2f}")
            print(f"Grade: {student['grade']}")
            break

    if not found:
        print("Student record not found.")


def delete_student():
    """Delete a student record by ID."""
    delete_id = input("Enter Student ID to delete: ")
    for student in students:
        if student["id"] == delete_id:
            students.remove(student)
            print("Record deleted successfully.")
            return
    print("Student record not found.")


def main():
    """Main program loop - controls the flow of the entire system."""
    while True:
        display_menu()
        choice = input("Select an option (1-5): ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("Exiting system. Goodbye!")
            break
        else:
            print("Invalid choice. Please select a number between 1 and 5.")


# ---------------------- PROGRAM ENTRY POINT ----------------------
if __name__ == "__main__":
    main()