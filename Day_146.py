# ========================= Question =========================
#
# You are given an integer NumPy array matrix with space-
# separated elements.
#
# The first line contains two integers representing the
# number of rows and columns of the matrix.
#
# Your task is to print the transpose and flatten results
# of the given NumPy array.
#
# Example:
#
# Input:
# 2 2
# 1 2
# 3 4
#
# Output:
# [[1 3]
#  [2 4]]
# [1 2 3 4]
#
# Important Points:
#
# 1. Import the NumPy module using import numpy.
#
# 2. Read the number of rows and columns of the matrix.
#
# 3. Read the integer elements and convert them into a
#    NumPy array.
#
# 4. Use transpose() or .T to interchange the rows and
#    columns of the array.
#
# 5. Use flatten() to convert the multidimensional array
#    into a one-dimensional array.
#
# 6. First, print the transpose array.
#
# 7. Then, print the flattened array.
#
# Finally, display the transpose and flatten results.
#
# ============================================================

# ======================= Solution ===========================
import numpy as np 

N, M = input().split()

ele = []
for _ in range(int(N)):
    temp = input().split()
    ele.append(temp)

my_arr =np.array(ele, dtype = int)

print(np.transpose(my_arr))
print(my_arr.flatten())
