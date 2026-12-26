# python3 3842_Toggle_Light_Bulbs.py

bulbs = [10,30,20,10]

# Output: [20,30]

count = {}

result = []

for num in bulbs:
    count[num] = count.get(num, 0)+1

for num , freq in count.items():
    if freq % 2 == 1:
        result.append(num)

print(sorted(result))