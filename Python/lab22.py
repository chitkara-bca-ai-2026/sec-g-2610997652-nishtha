file = open("report.txt", "w")

file.write("Annual Technology and AI Progress Report.\n")
file.write("The adoption of Artificial Intelligence accelerated across business units.\n")
file.write("AI algorithms improved diagnostic accuracy in healthcare operations.\n")
file.write("Data engineering pipelines were upgraded to support real-time data streaming.\n")
file.write("The company plans further investments in AI research and machine learning.\n")

file.close()

def search_keyword(filename, keyword):
    total = 0
    file = open(filename, "r")

    for line_no, line in enumerate(file, start=1):
        count = line.lower().count(keyword.lower())

        if count > 0:
            print("Line", line_no, ":", line.strip())
            total += count

    file.close()

    print("\nTotal occurrences found:", total)

    if total == 0:
        print("Keyword not found in the report.")

def display_document(filename):
    print("\nFull Report ")
    file = open(filename, "r")
    print(file.read())
    file.close()

def main():
    filename = "report.txt"
    print("\nWelcome to Keyword Search Utility!")

    while True:
        print("\nPlease select an option:")
        print("1. Search Keyword in Document")
        print("2. View Full Document")
        print("3. Exit")

        try:
            choice = int(input("\nEnter your choice: "))

            if choice == 1:
                keyword = input("Enter the keyword to search: ")
                if keyword.strip() == "":
                    print("Please enter a keyword.")
                    continue

                print("\nSearch Results:")
                search_keyword(filename, keyword)

            elif choice == 2:
                display_document(filename)

            elif choice == 3:
                print("\nThank you. Goodbye!")
                break

            else:
                print("Invalid choice. Choose a number from 1-3.")

        except ValueError:
            print("Please enter a valid number.")

if __name__ == "__main__":
    main()
