# ========================= Question =========================
# You are given a string and an integer r.
#
# Your task is to generate all possible combinations of the
# string for every size from 1 up to r.
#
# A combination means selecting characters where the order
# of the characters does not matter.
#
# For example:
#
# AC and CA are considered the same combination.
#
# The combinations must be printed in lexicographic
# (dictionary) sorted order.
#
# Print each combination on a separate line.
#
# Example:
#
# Input:
# HACK 2
#
# Output:
# A
# C
# H
# K
# AC
# AH
# AK
# CH
# CK
# HK
#
# Explanation:
#
# The string is "HACK" and r = 2.
#
# First, generate combinations of size 1:
#
# A
# C
# H
# K
#
# Then generate combinations of size 2:
#
# AC
# AH
# AK
# CH
# CK
# HK
#
# Since combinations do not consider order,
# CA is not printed separately because AC already represents
# the same selection.
# ============================================================


# ======================= Solution =======================
from itertools import combinations

def generate_combinations(string, r):
    # Generate combinations for sizes from 1 to r
    for i in range(1, r + 1):
        result = combinations(string, i)
        
        # Print each combination as a string
        for item in result:
            print(''.join(item))


# ======================== Usage =========================
string, r = input().split()

r = int(r)

# Sort the string before generating combinations
string = sorted(string)

# Call the function
generate_combinations(string, r)
