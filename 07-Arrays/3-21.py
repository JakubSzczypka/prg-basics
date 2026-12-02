###
# Separates even and odd numbers (even first, then odd)
#
arr = [7, 9, 2, 4, 5, 6]
print("arr =", arr)

evens = [x for x in arr if x % 2 == 0]
odds = [x for x in arr if x % 2 != 0]
arr = evens + odds

print("arr =", arr)
