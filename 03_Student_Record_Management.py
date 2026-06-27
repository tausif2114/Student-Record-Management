# Student Record Management

student_database = []

while True:
    print("\n===== Student Record Management =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = int(input("\nEnter your choice: "))

    match choice:

        # ------------------ ADD STUDENT ------------------
        case 1:
            add = int(input("How many students do you want to add? "))

            for i in range(add):
                print(f"\nEnter details for Student {i+1}")

                s_id = input("Student ID: ")
                s_name = input("Student Name: ")
                s_course = input("Student Course: ")
                s_marks = input("Student Marks: ")

                student = {
                    "Student ID": s_id,
                    "Student Name": s_name,
                    "Student Course": s_course,
                    "Student Marks": s_marks
                }

                student_database.append(student)

            print("\nStudents added successfully!")

        # ------------------ VIEW STUDENTS ------------------
        case 2:

            if not student_database:
                print("\nDatabase is empty.")

            else:
                print("\nStudent Records")

                for student in student_database:
                    print("----------------------------")
                    for key, value in student.items():
                        print(f"{key}: {value}")

        # ------------------ SEARCH STUDENT ------------------
        case 3:

            if not student_database:
                print("\nDatabase is empty.")

            else:
                search_id = input("Enter Student ID: ")

                found = False

                for student in student_database:

                    if student["Student ID"] == search_id:

                        print("\nStudent Found")
                        for key, value in student.items():
                            print(f"{key}: {value}")

                        found = True
                        break

                if not found:
                    print("Student not found.")

        # ------------------ UPDATE STUDENT ------------------
        case 4:

            if not student_database:
                print("\nDatabase is empty.")

            else:

                update_id = input("Enter Student ID to update: ")

                found = False

                for student in student_database:

                    if student["Student ID"] == update_id:

                        print("\nEnter New Details")

                        student["Student Name"] = input("New Name: ")
                        student["Student Course"] = input("New Course: ")
                        student["Student Marks"] = input("New Marks: ")

                        print("Student updated successfully.")

                        found = True
                        break

                if not found:
                    print("Student not found.")

        # ------------------ DELETE STUDENT ------------------
        case 5:

            if not student_database:
                print("\nDatabase is empty.")

            else:

                delete_id = input("Enter Student ID to delete: ")

                found = False

                for student in student_database:

                    if student["Student ID"] == delete_id:

                        student_database.remove(student)

                        print("Student deleted successfully.")

                        found = True
                        break

                if not found:
                    print("Student not found.")

        # ------------------ EXIT ------------------
        case 6:
            print("Thank you for using Student Record Management System.")
            break

        # ------------------ INVALID CHOICE ------------------
        case _:
            print("Invalid choice. Please try again.")