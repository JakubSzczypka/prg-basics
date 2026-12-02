###
# Calculates the number of vowels in entered text using regular expressions
#
import re

text = input('Enter text: ')
vowels = re.findall(r'[aeiouyAEIOUYąęóĄĘÓ]', text)
print('Number of vowels:', len(vowels))
