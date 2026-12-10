# python3 3903_Smallest_Stable_Index_I.py
nums = [5,0,1,4]
k = 3

# Output: 3

# Explanation:

# At index 0: The maximum in [5] is 5, and the minimum in [5, 0, 1, 4] is 0, so the instability score is 5 - 0 = 5.
# At index 1: The maximum in [5, 0] is 5, and the minimum in [0, 1, 4] is 0, so the instability score is 5 - 0 = 5.
# At index 2: The maximum in [5, 0, 1] is 5, and the minimum in [1, 4] is 1, so the instability score is 5 - 1 = 4.
# At index 3: The maximum in [5, 0, 1, 4] is 5, and the minimum in [4] is 4, so the instability score is 5 - 4 = 1.
# This is the first index with an instability score less than or equal to k = 3. Thus, the answer is 3.

n = len(nums)
for i in range(n):
   max_num =  max(nums[:i+1])
   nun_num =  min(nums[0+i:n])

   total = max_num-nun_num

   if total <= k:
      print(i)
else:
   print(-1)
