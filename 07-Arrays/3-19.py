###
# Uses MyArrays module on [7, 3, 8, 5, 2]
#
import MyArrays

numbers = [7, 3, 8, 5, 2]
mm = MyArrays.min_max(numbers)

print("Numbers:", ",".join(map(str, numbers)))
print("Second largest number:", MyArrays.second_largest(numbers))
print("Median:", MyArrays.median(numbers))
print("Smallest and largest number:", f"{mm[0]},{mm[1]}")
print("Numbers as a string:", MyArrays.to_minus_string(numbers))
