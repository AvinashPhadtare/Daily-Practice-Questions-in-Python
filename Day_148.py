# ========================= Question =========================
#
# You are given a space-separated list of numbers.
#
# Your task is to create a NumPy array, reverse the order of
# its elements, and print the reversed array with the element
# type float.
#
# Example:
#
# Input:
# 1 2 3 4 -8 -10
#
# Output:
# [-10.  -8.   4.   3.   2.   1.]
#
# Important Points:
#
# 1. Import the NumPy module using import numpy.
#
# 2. Use numpy.array() to convert the list of numbers into
#    a NumPy array.
#
# 3. The elements of the array must have the float data type.
#
# 4. Reverse the array so that the last element becomes the
#    first element and the first element becomes the last.
#
# 5. Print the reversed NumPy array.
#
# Finally, display the reversed array with elements of type
# float.
#
# ============================================================


# ======================= Solution ==========================

import numpy as np 

def arrays(arr):
    a = np.array(arr, dtype = float)
    return np.flip(a) 

    
arr = input().strip().split(' ')
result = arrays(arr)
print(result)
