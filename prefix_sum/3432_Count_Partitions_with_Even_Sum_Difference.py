# python3 3432_Count_Partitions_with_Even_Sum_Difference.py

nums = [10,10,3,7,6]
# Output: 4
# Explanation:
# The 4 partitions are:

# [10], [10, 3, 7, 6] with a sum difference of 10 - 26 = -16, which is even.
# [10, 10], [3, 7, 6] with a sum difference of 20 - 16 = 4, which is even.
# [10, 10, 3], [7, 6] with a sum difference of 23 - 13 = 10, which is even.
# [10, 10, 3, 7], [6] with a sum difference of 30 - 6 = 24, which is even.

count = 0
n = len(nums)

for i in range(n-1):
    total_sum = sum(nums[i+1:]) - sum(nums[0:i+1])
    if total_sum % 2 == 0:
        count += 1

print(count)