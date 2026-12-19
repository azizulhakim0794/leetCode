# python3 1331_Rank_Transform_of_an_Array.py
arr = [40, 40 ,10,20,30]
# Output: [4,4,1,2,3]
# Explanation: 40 is the largest element. 10 is the smallest. 20 is the second smallest. 30 is the third smallest.


set_arr = set()
count = {}
results = []

for num in sorted(arr):
    set_arr.add(num)

list_item = sorted(list(set_arr))

for i in range(len(list_item)):
    count[list_item[i]] = i+1

for i in range(len(arr)):
    results.append(count[arr[i]])

print(results)