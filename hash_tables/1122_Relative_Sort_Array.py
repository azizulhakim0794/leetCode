# python3 1122_Relative_Sort_Array.py
# arr1 = [2,3,1,3,2,4,6,7,9,2,19]
# arr2 = [2,1,4,3,9,6]

arr1 = [2,21,43,38,0,42,33,7,24,13,12,27,12,24,5,23,29,48,30,31]

arr2 = [2,42,38,0,43,21]

# sdfdsjk: [2, 42, 38, 0, 43, 21, 5, 7, 12, 13, 23, 24, 27, 29, 30, 31, 33, 48]
# Output: [2,42,38,0,43,21,5,7,12,12,13,23,24,24,27,29,30,31,33,48]

sorted_arr = sorted(arr1)
result = []
count = {}

for num in arr2:
    for i in range(len(sorted_arr)):
        if num == sorted_arr[i]:
            result.append(num)

for i in range(len(sorted_arr)):
    if sorted_arr[i] not in arr2:
        count[sorted_arr[i]] = count.get(sorted_arr[i], 0)+1


for num, freq in count.items():
    for _ in range(freq):
        result.append(num)

print(result)