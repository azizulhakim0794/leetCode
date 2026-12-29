# python3 2325_Decode_the_Message.py

key = "eljuxhpwnyrdgtqkviszcfmabo"
message = "zwx hnfx lqantp mnoeius ycgk vcnjrdb"
real_letters = "abcdefghijklmnopqrstuvwxyz"
count = {}
ans = ""
unick_item = []

for char in key:
    if char.isalpha() and char not in unick_item:
        unick_item.append(char)

for i in range(len(unick_item)):
    if char.isalpha():
        count[unick_item[i]] = real_letters[i]
        print(unick_item[i], real_letters[i])

for char in message:
    if char.isalpha() and char in count:
        ans+= count[char]
    else:
        ans += char

print(ans)

