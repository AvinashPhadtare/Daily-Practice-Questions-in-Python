# ========================= Question =========================
#
# You are given the number of shoes in a shop and a list
# containing the size of each available shoe.
#
# There are multiple customers. Each customer provides:
#   - The desired shoe size
#   - The price they are willing to pay
#
# A customer can buy the shoe only if their desired size
# is available in the shop.
#
# After a shoe is sold, its quantity decreases by 1.
#
# Your task is to calculate and print the total amount of
# money earned from all successful purchases.
#
# Example:
#
# Input:
# 10
# 2 3 4 5 6 8 7 6 5 18
# 6
# 6 55
# 6 45
# 6 55
# 4 40
# 18 60
# 10 50
#
# Output:
# 200
#
# Explanation:
# Two size-6 shoes are sold for 55 and 45,
# one size-4 shoe for 40, and one size-18 shoe for 60.
#
# Total = 55 + 45 + 40 + 60 = 200
#
# ============================================================

# ======================= Solution =======================

from collections import Counter

def calculate_total_earnings(shoe_sizes, customers):
    # Count the available shoe sizes 
    shoe_inventory = Counter(shoe_sizes)
    total_earnings = 0

    # Process each customer
    for size, price in customers:
        if shoe_inventory[size] > 0:
            total_earnings += price
            shoe_inventory[size] -= 1  # Decrease the quantity of the sold shoe

    return total_earnings

# ======================== Usage =========================

num_shoes = int(input())
shoe_sizes = list(map(int, input().strip().split()))
num_customers = int(input())
customers = []

for _ in range(num_customers):
    size, price = map(int, input().strip().split())
    customers.append((size, price))

total_earnings = calculate_total_earnings(shoe_sizes, customers)
print(total_earnings)
