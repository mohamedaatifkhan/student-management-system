students = []


def add_student():
    roll = input("Enter Roll No: ")
    name = input("Enter Name: ")
    branch = input("Enter Branch: ")

    python = int(input("Enter Python Marks: "))
    c_programming = int(input("Enter C Programming Marks: "))
    digital_electronics = int(input("Enter Digital Electronics Marks: "))

    student = [roll, name, branch, python, c_programming, digital_electronics]

    students.append(student)

    print("Student Added Successfully!")


def view_students():
    if len(students) == 0:
        print("No students found.")
    else:
        for student in students:
            print("----------------------")
            print("Roll No:", student[0])
            print("Name:", student[1])
            print("Branch:", student[2])
            print("Python:", student[3])
            print("C Programming:", student[4])
            print("Digital Electronics:", student[5])


def search_student():
    roll = input("Enter Roll No to Search: ")

    for student in students:
        if student[0] == roll:
            print("Student Found!")
            print("Name:", student[1])
            print("Branch:", student[2])
            print("Python:", student[3])
            print("C Programming:", student[4])
            print("Digital Electronics:", student[5])
            return

    print("Student Not Found!")


def result():
    roll = input("Enter Roll No: ")

    for student in students:
        if student[0] == roll:

            total = student[3] + student[4] + student[5]
            percentage = total / 3

            print("Name:", student[1])
            print("Total Marks:", total)
            print("Percentage:", percentage)

            if percentage >= 90:
                print("Grade: A+")
            elif percentage >= 80:
                print("Grade: A")
            elif percentage >= 70:
                print("Grade: B")
            elif percentage >= 60:
                print("Grade: C")
            elif percentage >= 40:
                print("Grade: D")
            else:
                print("Grade: F")

            return

    print("Student Not Found!")


while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Student Result")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        result()

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")