# python3 643_Maximum_Average_Subarray_I.py
# nums = [1,12,-5,-6,50,3]
# k = 4
# nums = [-5, -2, -10, -4]
# k = 2
nums = [1, 12, -5, -6, 50, 3]
k = 4
# Output: 12.75000
# Explanation: Maximum average is (12 - 5 - 6 + 50) / 4 = 51 / 4 = 12.75

# total_subarry_sum = float('-inf')


# for i in range(len(nums)):
#     for j in range(len(nums)):
#         if len(nums[i:j+1]) == k:
#             if sum(nums[i:j+1]) > total_subarry_sum:
#                     total_subarry_sum = sum(nums[i:j+1])

# print(float(total_subarry_sum/k))

current_sum = 0

for i in range(k):
    current_sum = sum(nums[:k])
    break

print(current_sum)

max_sum = current_sum

for i in range(k, len(nums)):
    print(nums[i-k], i , k)

    # 1. Remove the element leaving the window
    current_sum-= nums[i-k]

    # # 2. Add the new element
    current_sum += nums[i]

    # # 3. Update max_sum
    max_sum = max(max_sum, current_sum)


print(max_sum/k)



