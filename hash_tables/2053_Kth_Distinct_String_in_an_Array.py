# python3 2053_Kth_Distinct_String_in_an_Array.py
arr = ["a","b","a"]
k = 3
# Output: "a"
# Explanation:
# The only distinct strings in arr are "d" and "a".
# "d" appears 1st, so it is the 1st distinct string.
# "a" appears 2nd, so it is the 2nd distinct string.
# Since k == 2, "a" is returned. 

count = {}
itarate = 0
ans = ""

for char in arr:
    count[char] =count.get(char, 0 )+1


for char , freq in count.items():
    if freq == 1:
        itarate+=1
        ans = char
    if itarate == k:
        break
if itarate != k:
    print(" ")
else:
    print(ans)

