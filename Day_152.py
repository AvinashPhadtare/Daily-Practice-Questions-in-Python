# ========================== Question =========================
#
# You are given a spreadsheet containing information about
# several students.
#
# Each student has four fields:
#   - ID
#   - MARKS
#   - NAME
#   - CLASS
#
# The columns in the spreadsheet can appear in any order.
#
# Your task is to calculate the average marks of all students.
#
# The column names are always:
# ID, MARKS, NAME and CLASS
#
# Use namedtuple to create a convenient structure for storing
# each student's information and access the MARKS field directly
# instead of using tuple indexes.
#
# Finally, print the average marks rounded to 2 decimal places.
#
# Example:
#
# Input:
# 5
# ID MARKS NAME CLASS
# 1 97 Raymond 7
# 2 50 Steven 4
# 3 91 Adrian 9
# 4 72 Stewart 5
# 5 80 Peter 6
#
# Marks = 97, 50, 91, 72, 80
#
# Average = (97 + 50 + 91 + 72 + 80) / 5
#         = 78.00
#
# Output:
# 78.00
#
# Important Point:
#
# The column order can change. Therefore, the program should
# identify the MARKS column from the column names rather than
# assuming that MARKS is always at a fixed position.
#
# ============================================================

# ======================= Solution ==========================
from collections import namedtuple

n = int(input())
headers = input().split()
Student = namedtuple('Student',headers)

total = 0

for _ in range(n):
    student = Student(*input().split())
    total += int(student.MARKS)

print(f"{total / n:.2f}")
