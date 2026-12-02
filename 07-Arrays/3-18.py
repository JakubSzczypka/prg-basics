###
# Counts occurrences of a value in a tuple
#
t = (50, 20, 40, 50, 30, 50)
val = 50
print("Tuple:", ",".join(map(str, t)))
print("Value:", val)
print("Number of occurrences:", t.count(val))
