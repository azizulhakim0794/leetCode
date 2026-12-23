# python3 1399_Count_Largest_Group.py
n = 13
# Output: 4
# Explanation: There are 9 groups in total, they are grouped according sum of its digits of numbers from 1 to 13:
# [1,10], [2,11], [3,12], [4,13], [5], [6], [7], [8], [9].
# There are 4 groups with largest size.

count = {}

for i in range(1, n+1):

    str_ = str(i)
    total = 0
    for j in range(len(str_)):
        total+= int(str_[j])

    count[total] = count.get(total, 0)+1

max_freq = max(count.values())

result = 0

for num, freq in count.items():
    if freq == max_freq:
        result += 1

print(result)
