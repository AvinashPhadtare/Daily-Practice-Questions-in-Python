# ========================= Question =========================
#
# You are given a list of items purchased from a supermarket.
#
# Each item contains:
#   - item_name
#   - price
#
# The same item can appear multiple times in the list.
#
# Your task is to calculate the total price (net price) for
# each unique item.
#
# If an item appears more than once, add all its prices together.
#
# Print each item and its total price in the order in which
# the item first appeared.
#
# Example:
#
# Input:
# 9
# BANANA FRIES 12
# POTATO CHIPS 30
# APPLE JUICE 10
# CANDY 5
# APPLE JUICE 10
# CANDY 5
# CANDY 5
# CANDY 5
# POTATO CHIPS 30
#
# Explanation:
#
# BANANA FRIES  -> 12
# POTATO CHIPS  -> 30 + 30 = 60
# APPLE JUICE   -> 10 + 10 = 20
# CANDY         -> 5 + 5 + 5 + 5 = 20
#
# The first occurrence order is:
# BANANA FRIES, POTATO CHIPS, APPLE JUICE, CANDY
#
# Output:
# BANANA FRIES 12
# POTATO CHIPS 60
# APPLE JUICE 20
# CANDY 20
#
# Important Point:
#
# Use OrderedDict to store each item and its total price
# while maintaining the order of its first occurrence.
#
# ============================================================


# ======================= Solution ==========================
from collections import OrderedDict

N = int(input())
ordered_dict = OrderedDict()

for _ in range(N):
    item_name, net_price = input().split()
    net_price = int(net_price)

    if item_name in ordered_dict:
        net_price = ordered_dict[item_name] + net_price

    ordered_dict[item_name] = net_price

# Printing the Result 
for item, price in ordered_dict.items():
    print(item, price)
