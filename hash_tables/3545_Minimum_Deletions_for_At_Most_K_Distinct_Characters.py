# python3 3545_Minimum_Deletions_for_At_Most_K_Distinct_Characters.py

s = "yyyzz"
k = 1

# Output: 2

# s has three distinct characters: 'a', 'b' and 'c', each with a frequency of 1.
# Since we can have at most k = 2 distinct characters, remove all occurrences of any one character from the string.
# For example, removing all occurrences of 'c' results in at most k distinct characters. Thus, the answer is 1.

count = {}

for char in s:
    count[char] = count.get(char,0)+1

sorted_items = sorted(count.items(), key=lambda item: item[1], reverse=True)

if len(sorted_items) == k:
    print(0)
else:
    total = 0
    least_item = sorted_items[k:]
    for item in least_item:
        total+= item[1]
    print(total)

    