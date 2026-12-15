# ========================= Question =========================
# You are given a string and an integer r.
#
# Your task is to generate all possible permutations of size r
# from the given string.
#
# A permutation means:
# Arrange the characters in different possible orders.
#
# Each character can be used only once in a permutation.
#
# The permutations must be printed in lexicographic
# (dictionary) sorted order.
#
# Print each permutation on a separate line.
#
# Example:
#
# Input:
# HACK 2
#
# Output:
# AC
# AH
# AK
# CA
# CH
# CK
# HA
# HC
# HK
# KA
# KC
# KH
#
# Explanation:
#
# The string is "HACK" and r = 2.
#
# We need to create all possible arrangements of 2 characters
# from H, A, C, and K.
#
# For example:
#
# AC
# CA
# AH
# HA
# etc.
#
# All permutations are printed in lexicographic sorted order.
# ============================================================


# ======================= Solution =======================
from itertools import permutations

def generate_permutations(string, r):
    # Generate all permutations of size r
    result = permutations(string, r)

    # Print each permutation as a string
    for item in result:
        print(''.join(item))


# ======================== Usage =========================
string, r = input().split()

r = int(r)

# Sort the string before generating permutations
string = sorted(string)

# Call the function
generate_permutations(string, r)
