# python3 1394_Find_Lucky_Integer_in_an_Array.py
arr = [2,2,3,4]
# Output: 2
# Explanation: The only lucky number in the array is 2 because frequency[2] == 2.

count = {}
result = set()

for num in arr:
    count[num] = count.get(num,0)+1
    # result.add(arr)

for num , freq in count.items():
    if num == freq:
        result.add(num)

if len(result) > 0:
    print(max(result))
else:
    print(-1)



