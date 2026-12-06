# ========================= Question =========================

# You are given two groups of words: Group A and Group B.
#
# Group A contains n words, and Group B contains m words.
# Words in Group A may be repeated.
#
# For each word in Group B, find all the positions at which
# that word occurs in Group A.
#
# Print the positions using 1-based indexing.
#
# If a word from Group B does not occur in Group A, print -1.
#
# Example:
#
# Group A:
# a
# a
# b
# a
# b
#
# Group B:
# a
# b
#
# Output:
# 1 2 4
# 3 5
#
# Explanation:
#
# 'a' occurs at positions 1, 2 and 4 in Group A.
# 'b' occurs at positions 3 and 5 in Group A.
#
# If a word such as 'c' is present in Group B but not in
# Group A, print -1.
#
# The task can be solved efficiently using defaultdict by
# storing each word along with the list of its positions.
#
# ============================================================

# ======================= Solution =======================
from collections import defaultdict

def find_word_positions(group_a, group_b):
    # Create a dictionary to store positions of each word in Group A
    word_positions = defaultdict(list)

    # Store the positions of each word in Group A
    for index, word in enumerate(group_a):
        word_positions[word].append(index + 1)

    # For each word in Group B, print its positions or -1 if not found
    for word in group_b:
        if word in word_positions:
            print(' '.join(map(str, word_positions[word])))
        else:
            print(-1)


# ======================== Usage =========================

n, m = map(int, input().split())

group_a = []
for _ in range(n):
    group_a.append(input().strip())

group_b = []
for _ in range(m):
    group_b.append(input().strip())

find_word_positions(group_a, group_b)
