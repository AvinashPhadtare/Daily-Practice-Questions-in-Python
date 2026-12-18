# ======================== Question ========================
#
# Write a function clean_text(text, stop_words) that cleans
# a sentence in this order:
#
# - Make everything lowercase.
# - Remove every character that is not a letter, a digit or
#   a space.
# - Split the text into words and drop every word that is in
#   stop_words.
# - Join the remaining words with a single space.
#
# Do not use regex.
#
# Constraints:
#
# - 0 ≤ len(text) ≤ 10^5
# - stop_words is a list of lowercase words (at most 1000
#   words)
#
# Example 1:
#
# Input:
# text = "The cat, and THE dog!!"
# stop_words = ["the", "and"]
#
# Output:
# "cat dog"
#
# Example 2:
#
# Input:
# text = "  Hello,   World!!  AI is 2x FUN. "
# stop_words = ["is"]
#
# Output:
# "hello world ai 2x fun"
#
# Explanation:
#
# After making it lowercase and removing symbols, the text
# is "the cat and the dog". Dropping "the" and "and" leaves
# "cat dog".
# ============================================================


# ======================== Solution ========================
def clean_text(text: str, stop_words: list):
    text = text.lower() 
    stop_words = set(stop_words) 
    string = ""

    for ch in text:
        if ch.isalnum() or ch == " ":
            string += ch

    words = text.split()

    result = []

    for ch in words:
        if ch not in stop_words:
            result.append(ch)

    return " ".join(result)


# ======================== Example ========================
print(clean_text("The cat, and THE dog!!", ["the", "and"]))
print(clean_text("  Hello,   World!!  AI is 2x FUN. ", ["is"]))
