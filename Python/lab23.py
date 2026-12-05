import os

if not os.path.exists("student_marks.txt"):
    file = open("student_marks.txt", "w")
    file.write("Aryan,75\n")
    file.write("Riya,93\n")
    file.write("Kirti,78\n")
    file.close()

def store_student(filename, name, marks):
    file = open(filename, "a")
    file.write(name + "," + str(marks) + "\n")
    file.close()

    print("Record saved successfully!")

def display_records(filename):
    file = open(filename, "r")
    students = []
    marks = []

    for line in file:
        data = line.strip().split(",")

        if len(data) == 2:
            name = data[0]
            mark = int(data[1])

            students.append(name)
            marks.append(mark)

    file.close()

    if len(students) == 0:
        print("No records found!")
        return

    print("\nSTUDENT MARKS")
    print("No.   Name       Marks")

    for i in range(len(students)):
        print(i + 1, "   ", students[i], "      ", marks[i])

    total = sum(marks)
    average = total / len(marks)

    print("Total Students:", len(students))
    print("Total Marks:", total)
    print("Class Average: {:.2f}".format(average))

def main():

    filename = "student_marks.txt"

    print("\nWelcome to Student Marks File Handling Tool!")

    while True:

        print("\n1. Add Student Marks")
        print("2. Display Records and Class Average")
        print("3. Exit")

        try:
            choice = int(input("\nEnter your choice: "))

            if choice == 1:

                name = input("Enter student name: ").strip()

                if name == "":
                    print("Name cannot be empty!")
                    continue
                marks = int(input("Enter marks (0-100): "))

                if marks >= 0 and marks <= 100:
                    store_student(filename, name, marks)
                else:
                    print("Please enter marks between 0 and 100.")

            elif choice == 2:
                display_records(filename)

            elif choice == 3:
                print("\nThank you. Goodbye!")
                break

            else:
                print("Invalid choice. Please enter a valid number.")

        except ValueError:
            print("Please enter a valid number.")

if __name__ == "__main__":
    main()
