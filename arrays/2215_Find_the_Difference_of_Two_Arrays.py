# python3 2215_Find_the_Difference_of_Two_Arrays.py

nums1 = [1,2,3]
nums2 = [2,4,6]
# Output: [[1,3],[4,6]]
# Explanation:
# For nums1, nums1[1] = 2 is present at index 0 of nums2, whereas nums1[0] = 1 and nums1[2] = 3 are not present in nums2. Therefore, answer[0] = [1,3].
# For nums2, nums2[0] = 2 is present at index 1 of nums1, whereas nums2[1] = 4 and nums2[2] = 6 are not present in nums1. Therefore, answer[1] = [4,6].

answer = []
temp = []

for num in nums2:
    if num not in nums1:
        temp.append(num)
answer.append(temp)

temp = []

for num in nums1:
    if num not in nums2:
        temp.append(num)
answer.append(temp)

print(answer)

# for num, freq in count.items():

