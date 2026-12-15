# python3 599_Minimum_Index_Sum_of_Two_Lists.py

# list1 = ["Shogun","Tapioca Express","Burger King","KFC"]
# list2 = ["Piatti","The Grill at Torrey Pines","Hungry Hunter Steakhouse","Shogun"]
list1 = ["A", "B", "C", "D", "E"]
list2 = ["E", "D", "C", "B", "A"]
# Output: ["Shogun"]
# Explanation: The only common string is "Shogun".

count1 = {}
count2 = {}
sum_count = {}
result = []

for i in range(len(list1)):
    count1[list1[i]] = i

for i in range(len(list2)):
    count2[list2[i]] = i

for word, freq in count1.items():
    if count2.get(word) != None:
        sum_count[word] = freq + count2.get(word)
        

if len(sum_count) > 0:
    min_freq = set()

    for word, freq in sum_count.items():
        min_freq.add(freq)

    for word , freq in sum_count.items():
        if freq == min(min_freq):
            result.append(word)

print(result)