# python3 1941_Check_if_All_Characters_Have_Equal_Number_of_Occurrences.py
s = "abacbc"
# Output: true
# Explanation: The characters that appear in s are 'a', 'b', and 'c'. All characters occur 2 times in s.

count = {}

for char in s:
    count[char] = count.get(char, 0)+1

for char, freq in count:
    if count.get(s[0]) != freq:
        print(False)
else:
    print(True)