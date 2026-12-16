# python3 1512_Number_of_Good_Pairs.py
nums = [1,2,3]
# Output: 4
# Explanation: There are 4 good pairs (0,3), (0,4), (3,4), (2,5) 0-indexed.

count = 0

for i in range(len(nums)):
    for j in range(len(nums)):
        if nums[i] == nums[j] and i < j:
            count+=1
print(count)