filename = input("Enter the filename: ")

try:
  with open(filename, 'r') as file:
    content = file.read()
    modified_content = content.upper()

  with open("final.txt", 'w') as file:
    file.write(modified_content)
except FileNotFoundError:
    print("File not found")
