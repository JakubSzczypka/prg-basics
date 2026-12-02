###
# Returns and prints randomly selected array elements
#
import random

def rand_elem(array):
    return random.choice(array)

arr = [10, 20, 30, 40, 50, 60]
print("Array:", arr)
for _ in range(4):
    print("Random element:", rand_elem(arr))
