# python3 3884_First_Matching_Character_From_Both_Ends.py
s = "abcdab"

# Output: 1
n = len(s)
for i in range(len(s)):
    if s[i] == s[n - i- 1]:
        print(min(i, n - i- 1))
else:
    print(-1)