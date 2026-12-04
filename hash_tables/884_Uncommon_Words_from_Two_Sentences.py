# python3 884_Uncommon_Words_from_Two_Sentences.py

s1 = "this apple is sweet"
s2 = "this apple is sour"
s1 = "apple apple"
s2 = "banana"

new_arr = s1.split(" ")+ s2.split(" ")

count = {}

results = []

for i in range(len(new_arr)):
    count[new_arr[i]] = count.get(new_arr[i], 0)+1

for item , count in count.items():
    if count == 1:
        results.append(item)

print(results)

# Output: ["sweet","sour"]

# Explanation:

# The word "sweet" appears only in s1, while the word "sour" appears only in s2.