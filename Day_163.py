# ======================== Question ========================
#
# In machine learning we often scale numbers so they all sit
# between 0 and 1.
#
# Write a function min_max_scale(nums) that returns a new
# list where each number x becomes (x - smallest) / (largest
# - smallest), rounded to 2 decimal places.
#
# If all numbers are equal, return 0.0 for every item.
#
# Constraints:
#
# - 1 ≤ len(nums) ≤ 10^5
# - -10^6 ≤ nums[i] ≤ 10^6
#
# Example 1:
#
# Input:
# nums = [10, 20, 30]
#
# Output:
# [0.0, 0.5, 1.0]
#
# Example 2:
#
# Input:
# nums = [2, 4, 8]
#
# Output:
# [0.0, 0.33, 1.0]
#
# Explanation:
#
# For [10, 20, 30] the smallest is 10 and the largest is 30.
# The number 20 becomes (20 - 10) / (30 - 10) = 0.5.
# ============================================================


# ======================== Solution ========================

def min_max_scale(nums: list):
    if not 1 <= len(nums) <= 100000:
        return "nums are out of range"
    result = []
    min_num = min(nums)
    max_num = max(nums)
    if min_num == max_num:
        return [0.0] * len(nums)
    for num in nums:
        scaled_value = (num - min_num) / (max_num - min_num)
        result.append(round(scaled_value, 2))
    return result

# ======================== Test Cases ========================
if __name__ == "__main__":
    nums = [10, 20, 30]
    print(min_max_scale(nums))  # Expected Output: [0.0, 0.5, 1.0]

    nums = [2, 4, 8]
    print(min_max_scale(nums))  # Expected Output: [0.0, 0.33, 1.0]

    nums = [5, 5, 5]
    print(min_max_scale(nums))  # Expected Output: [0.0, 0.0, 0.0]

    nums = [-10, 0, 10]
    print(min_max_scale(nums))  # Expected Output: [0.0, 0.5, 1.0]

    # Test Case 5
    nums = [1000000, -1000000]
    print(min_max_scale(nums))  # Expected Output: [1.0, 0.0]
