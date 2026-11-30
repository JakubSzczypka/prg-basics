###
# Prints employees employed in a specified position.
#

# Employee List
file_name = '08-FileHandling/it_company.csv'

# Position
job_title = 'Software Engineer'

with open(file_name) as file:
    i = 0
    for line in file:
        if job_title in line:
            print(f"{i}: {line.strip()}")
            i += 1