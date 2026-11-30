# ========================= Question =========================
#
# You are given a space-separated list of nine integers.
#
# Your task is to convert this list into a 3x3 NumPy array.
#
# Example:
#
# Input:
# 1 2 3 4 5 6 7 8 9
#
# Output:
# [[1 2 3]
#  [4 5 6]
#  [7 8 9]]
#
# Important Points:
#
# 1. Import the NumPy module using import numpy.
#
# 2. Read the space-separated integers from the input.
#
# 3. Use numpy.array() to convert the list of integers into
#    a NumPy array.
#
# 4. Use reshape() to change the dimensions of the array.
#
# 5. The array must contain 3 rows and 3 columns.
#
# 6. The original order of the elements must remain unchanged.
#
# Finally, print the 3x3 NumPy array.
#
# ============================================================


# ======================= Solution ==========================
import numpy as np 

arr = input().strip().split(' ')

my_arr = np.array(arr, dtype = int)

print(np.reshape(my_arr, (3,3)))
