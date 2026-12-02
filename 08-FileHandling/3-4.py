###
# Calculates the total value of money spent
#
import re  # module for regular expressions

# file name with shopping report
email_file = 'report.txt'

# read the content of email
with open(email_file, 'r', encoding='utf-8') as file:
    email = file.read()

# regular expression pattern for amounts (e.g., €12.50 or €100 or 12.50€)
pattern = r'€\s*(\d+(?:[.,]\d+)?)'

# extract numbers from email
amounts = re.findall(pattern, email)

# calculate the total purchases
total = 0.0
for amount in amounts:
    total += float(amount.replace(',', '.'))

# print result
print(f'Total money spent: €{total:.2f}')
