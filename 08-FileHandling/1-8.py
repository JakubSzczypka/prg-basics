def read_from_file(name):
    with open(name) as file:
        content = file.read()
    return content

# reads the entire file and splits lines into array
file_content = read_from_file('08-FileHandling/pets.txt')
file_lines = file_content.split()
file = len(file_lines)
print(file)

