# python3 1588_Sum_of_All_Odd_Length_Subarrays.py

arr = [1,4,2,5,3]
# Output: 58
# Explanation: The odd-length subarrays of arr and their sums are:
n = len(arr)
result = 0

# for i in range(n):
#     total = (i + 1) * (n - i)

#     odd_count = (total + 1) // 2

#     result += arr[i] * odd_count

# print(result)


for i,val in enumerate(arr):
    print(i, val)