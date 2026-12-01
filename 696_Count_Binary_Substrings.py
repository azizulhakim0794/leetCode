# python3 696_Count_Binary_Substrings.py
s = "1010001"
# Output: 6

subarrays = set()

count_bi = {}

results = 0

# prevent the duplicate item
for i in range(len(s)):
    for j in range(len(s)):
        if s[i:j+1] != '':
            subarrays.add(s[i:j+1])

# convert into a  list
list_item = list(subarrays)

# count the items
for i in range(len(list_item)):
    count_bi = {}

    for j in range(len(list_item[i])):
        first_item = list_item[i][0]
        last_item = list_item[i][len(list_item[i])-1]
        if first_item != last_item:
            count_bi[list_item[i][j]] = count_bi.get(list_item[i][j], 0)+1


    if count_bi.get('0') == count_bi.get('1') and count_bi.get('1') != None:
        results+= 1

print(sorted(subarrays) , results)