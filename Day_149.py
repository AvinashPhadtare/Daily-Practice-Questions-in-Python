# ========================= Question =========================
#
# You are given a string containing a regular expression (regex).
#
# Your task is to check whether the given regex is valid or not.
#
# Example:
#
# Input:
# 2
# .*\+
# .*+
#
# Output:
# True
# False
#
# Explanation:
#
# .*\+ -> Valid regex, so print True.
# .*+  -> Invalid regex because it contains a multiple-repeat
#         error, so print False.
#
# Important Points:
#
# 1. Import the re module to work with regular expressions.
#
# 2. Use re.compile() to check whether a regex is valid.
#
# 3. If the regex is valid, print True.
#
# 4. If the regex is invalid, Python raises a re.error exception.
#
# 5. Use try and except to handle the exception and print False.
#
# 6. Repeat this process for the given number of test cases.
#
# Finally, print True or False for each test case.
#
# ============================================================

# ======================= Solution ==========================
import re

T = int(input())

for _ in range(T):
    s = input()

    try:
        re.compile(s)
        print(True)
    except re.error:
        print(False)
