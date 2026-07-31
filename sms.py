# sms
students = {}


def add_student():
    print("\n--- Add New Student ---")
    
    # TRY block: Code that might cause an error
    try:
        student_id = input("Enter Student ID (numbers only): ")
        # Convert ID to integer to make sure it's a valid number
        student_id = int(student_id)
        if student_id in students:
            print("Error: A student with this ID already exists!")
            return

        name = input("Enter Student Name: ")
        grade = input("Enter Student Grade (0-100): ")
        grade = float(grade)
        
        if grade < 0 or grade > 100:
            print("Error: Grade must be between 0 and 100.")
            return

    except ValueError:
        print("Invalid input! Please enter valid numbers for ID and Grade.")

    else:
        students[student_id] = {"name": name, "grade": grade}
        print(f"Success! Added student '{name}'.")

    finally:
        print("(Finished 'Add Student' attempt)")


def search_student():
    print("\n--- Search Student ---")
    
    try:
        student_id = int(input("Enter Student ID to search: "))
        
        if student_id not in students:
            raise KeyError("Student ID not found!")

    except ValueError:
        print("Invalid input! Student ID must be a number.")
    except KeyError as error:
        print(error)

    else:
        student = students[student_id]
        print("\nStudent Found:")
        print(f"ID:    {student_id}")
        print(f"Name:  {student['name']}")
        print(f"Grade: {student['grade']}")

    finally:
        print("(Finished 'Search Student' attempt)")


def display_all_students():
    print("\n--- All Students ---")
    
    try:
        if len(students) == 0:
            raise Exception("No students found in the system.")

    except Exception as error:
        print(error)

    else:
        for sid, info in students.items():
            print(f"ID: {sid} | Name: {info['name']} | Grade: {info['grade']}")

    finally:
        print("(Finished 'Display All' attempt)")



while True:
    print("\n==============================")
    print("   STUDENT MANAGEMENT SYSTEM  ")
    print("==============================")
    print("1. Add Student")
    print("2. Search Student")
    print("3. View All Students")
    print("4. Exit")

    choice = input("\nChoose an option (1-4): ")

    if choice == "1":
        add_student()
    elif choice == "2":
        search_student()
    elif choice == "3":
        display_all_students()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid option! Please enter a number from 1 to 4.")