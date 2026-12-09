# ========================= Question =========================
# You are given a string and an integer r.
#
# Your task is to generate all possible combinations of size r
# from the string, allowing the same character to be selected
# more than once.
#
# This means that individual characters can be repeated in
# a combination.
#
# However, the order of characters does not matter.
#
# For example:
#
# AA is allowed.
#
# AC and CA are considered the same combination, so only AC
# should be printed.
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
# AA
# AC
# AH
# AK
# CC
# CH
# CK
# HH
# HK
# KK
#
# Explanation:
#
# The string is "HACK" and r = 2.
#
# Since replacement is allowed, the same character can be
# selected more than once.
#
# Therefore:
#
# AA
# CC
# HH
# KK
#
# are valid combinations.
#
# Since this is a combination, order does not matter.
# Therefore:
#
# AC and CA
#
# are considered the same, and only AC is printed.
# ============================================================

# ======================= Solution ===========================
from itertools import combinations_with_replacement

def generate_combinations_with_replacement(string, r):

    # Generate combinations with replacement of size r
    result = combinations_with_replacement(string, r)
    
    # Print each combination as a string
    for item in result:
        print(''.join(item))


# ========================== Usage ============================
string, r = input().split()

r = int(r)

# Sort the string before generating combinations with replacement
string = sorted(string)

# Call the function
generate_combinations_with_replacement(string, r)
