# python3 1207_Unique_Number_of_Occurrences.py
arr = [1,2,2,1,1,3]
# Output: true
# Explanation: The value 1 has 3 occurrences, 2 has 2 and 3 has 1. No two values have the same number of occurrences.

count = {}
freq = []
frq = set()

for num in arr:
    count[num] = count.get(num,0)+1

for item,f in count.items():
    freq.append(f)
    frq.add(f)

if len(freq) == len(frq):
    print(True)
else:
    print(False)

# print(count)