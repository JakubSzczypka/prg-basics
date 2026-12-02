###
# Prints Graphic Designers from it_company.csv using the csv module
#
import csv

print('GRAPHIC DESIGNERS')
print('=================')

with open('it_company.csv', 'r', encoding='utf-8', newline='') as file:
    reader = csv.DictReader(file)
    for row in reader:
        if row.get('Job Title') == 'Graphic Designer':
            print(f"{row['First Name']} {row['Last Name']},{row['Email']}")
