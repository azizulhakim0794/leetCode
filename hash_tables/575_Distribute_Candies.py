# python3 575_Distribute_Candies.py

candyType = [1,1,1,1,2,3,4,5,6,7]
# Output: 3
# Explanation: Alice can only eat 6 / 2 = 3 candies. Since there are only 3 types, she can eat one of each type.

count = {}
n_type = len(candyType) // 2
total_candy = 0

for num in candyType:
    count[num] = count.get(num, 0)+1

total_candy = len(count.items())

if n_type >= total_candy:
    print(total_candy)
else:
    print(n_type)