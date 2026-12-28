# python3 442_Find_All_Duplicates_in_an_Array.py

nums = [4,3,2,7,8,2,3,1]
inde = [3,2,1,6,7,1,2,0]
# Output: [2,3]

# count = {}
# results = []

# for num in nums:
#     count[num] = count.get(num, 0)+1

# # print(count)


# for num, freq in count.items():
#     if freq == 2:
#         results.append(num)

# print(sorted(results))

results = []

for num in nums:
    index = abs(num) - 1
    item = nums[index]

    if item < 0:
        results.append(abs(num))
    else:
        nums[index] = -item
   

print(results)