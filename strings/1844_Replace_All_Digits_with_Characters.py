# python3 1844_Replace_All_Digits_with_Characters.py
s = "a1c1e1"
# Output: "abcdef"
# Explanation: The digits are replaced as follows:
# - s[1] -> shift('a',1) = 'b'
# - s[3] -> shift('c',1) = 'd'
# - s[5] -> shift('e',1) = 'f'

ans = ""

def shift(char, amount):
    return chr((ord(char) - ord('a') + amount) + ord('a'))

for i in range(len(s)):
    if s[i].isdigit():
        ans+= shift(s[i-1], int(s[i]))
    else:
        ans+=s[i]

print(ans)