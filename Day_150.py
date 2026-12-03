# ========================= Question =========================
#
# You are given the full name of a person.
#
# Your task is to capitalize the first character of every word
# in the name.
#
# Example:
#
# Input:
# chris alan
#
# Output:
# Chris Alan
#
# Each word should have its first character capitalized.
#
# Important Point:
#
# Only the first character of a word is capitalized.
# If the first character is a number, it remains unchanged.
#
# For example:
#
# 12abc -> 12abc
#
# The remaining characters of the word should also remain
# unchanged.
#
# Finally, print the correctly capitalized full name.
#
# ============================================================

# ======================= Solution ==========================
def cap(s):
    return " ".join(word.capitalize() for word in s.split(" "))

s = input()

result = cap(s)

print(result)
