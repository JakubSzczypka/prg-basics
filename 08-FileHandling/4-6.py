###
# Calculates number of lines, characters, and words for a given text file
#
file_name = input('File name: ')

try:
    with open(file_name, 'r', encoding='utf-8') as file:
        content = file.read()
        lines = content.splitlines()
        num_lines = len(lines)
        num_chars = len(content)
        num_words = len(content.split())

    print(f'Number of lines: {num_lines}')
    print(f'Number of characters: {num_chars}')
    print(f'Number of words: {num_words}')
except FileNotFoundError:
    print(f'Error: File "{file_name}" does not exist.')
