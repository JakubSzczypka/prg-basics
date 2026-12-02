###
# Calculates, prints, and saves integers 1..100 with their 2nd and 3rd powers
#
output_file = 'powers.txt'

with open(output_file, 'w', encoding='utf-8') as file:
    for n in range(1, 101):
        line = f'{n},{n ** 2},{n ** 3}'
        print(line)
        file.write(line + '\n')
