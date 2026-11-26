import os

file_name = "document.txt"

if not os.path.exists(file_name):
  with open(file_name, "w") as f:
    f.write("Artificial Intelligence is transforming modern industries.\n")
    f.write(
        "Python provides powerful libraries for text processing and data"
        " analysis.\n"
    )
    f.write(
        "Developers use file handling to store and retrieve persistent"
        " records.\n"
    )
    f.write(
        "Modular programming ensures code is clean, reusable, and easy to"
        " maintain."
    )


def get_document_statistics(filename):
  f = open(filename, "r")
  lines = f.readlines()
  f.close()

  line_count = len(lines)
  word_count = 0
  char_count = 0

  for line in lines:
    words = line.split()
    word_count = word_count + len(words)
    char_count = char_count + len(line)

  return (line_count, word_count, char_count)


def display_document(filename):
  print("Document Preview (" + filename + ")")
  f = open(filename, "r")
  lines = f.readlines()
  f.close()

  count = 1
  for line in lines:
    print(str(count) + " | " + line.strip())
    count = count + 1

print("     DOCUMENT STATISTICS ANALYZER     ")

while True:
  print("\nSelect an operation:")
  print("1. Calculate Document Statistics")
  print("2. Display Document Content")
  print("3. Exit")

  choice = input("\nEnter choice (1-3): ")

  if choice == "1":
    if os.path.exists(file_name):
      stats = get_document_statistics(file_name)
      print("         DOCUMENT REPORT          ")
      print("Target File: ", file_name)
      print("Total Lines: ", stats[0])
      print("Total Words: ", stats[1])
      print("Total Characters: ", stats[2])
    else:
      print("File not found!")

  elif choice == "2":
    if os.path.exists(file_name):
      print()
      display_document(file_name)
    else:
      print("File not found!")

  elif choice == "3":
    print("Thank you for using Document Statistics Analyzer. Goodbye!")
    break

  else:
    print("Invalid choice! Try again.")