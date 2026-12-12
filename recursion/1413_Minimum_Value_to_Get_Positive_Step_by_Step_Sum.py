# python3 1413_Minimum_Value_to_Get_Positive_Step_by_Step_Sum.py
nums =[-3,2,-3,4,2]

# Output: 5
# Explanation: If you choose startValue = 4, in the third iteration your step by step sum is less than 1.
# step by step sum
# startValue = 4 | startValue = 5 | nums
#   (4 -3 ) = 1  | (5 -3 ) = 2    |  -3
#   (1 +2 ) = 3  | (2 +2 ) = 4    |   2
#   (3 -3 ) = 0  | (4 -3 ) = 1    |  -3
#   (0 +4 ) = 4  | (1 +4 ) = 5    |   4
#   (4 +2 ) = 6  | (5 +2 ) = 7    |   2

min_num = 0

min_num = min(nums)

if min_num > 0 :
    print(1)
    
else:
    min_num = 1

def find_min_val(min_num, nums, pre=0):
    pre = min_num

    for i in range(len(nums)):

        if min_num != 0:
            min_num+= nums[i]

        if min_num < 0:
            return find_min_val(pre+1, nums)

    if min_num == 0:
        return find_min_val(pre+1, nums)
    
    return pre

ans = find_min_val(min_num, nums)

print(ans)

