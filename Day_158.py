# ========================= Question =========================
# You are given two lists of integers.
#
# The first list is list A.
# The second list is list B.
#
# Your task is to compute the Cartesian product of A and B.
#
# The Cartesian product means:
# Take every element from A and pair it with every element from B.
#
# The result should contain tuples in sorted order.
#
# Print all the tuples separated by spaces.
#
# Example:
#
# Input:
# 1 2
# 3 4
#
# Output:
# (1, 3) (1, 4) (2, 3) (2, 4)
#
# Another Example:
#
# Input:
# 1 2 3
# 4 5
#
# Output:
# (1, 4) (1, 5) (2, 4) (2, 5) (3, 4) (3, 5)
# =========================================================

# ======================= Solution =======================
from hmac import new
from itertools import product

def cartesian_product(A, B):
    # Compute the Cartesian product using itertools.product
    result = list(product(A, B))
    
    # Sort the result
    result.sort()
    
    # Print the tuples separated by spaces
    print(' '.join(str(t) for t in result))


# ======================== Usage =========================
A = list(map(int, input().strip().split()))
B = list(map(int, input().strip().split()))   

cartesian_product(A, B) 
