# python3 1456_Maximum_Number_of_Vowels_in_a_Substring_of_Given_Length.py
s = "weallloveyou"
k = 7
# Output: true

# vol = {'a','e','i','o','u'}

# count = 0
# temp = 0

# for i in range(len(s)):

#     value = s[i]
#     if value in vol:
#         temp+=1
#     if temp > count:
#         count = temp
#     if (i+1) % k == 0:
#         temp = 0

# print(count)

vol = {'a', 'e', 'i', 'o', 'u'}

window_vowels = 0
max_vowel_count = 0

for i in range(k):
    if s[i] in vol:
        window_vowels += 1

max_vowel_count = window_vowels
print(max_vowel_count)

for i in range(k, len(s)):

    if s[i] in vol:
        window_vowels+= 1
    if s[i-k] in vol:
        window_vowels-=1

    max_vowel_count = max(max_vowel_count, window_vowels)


print(max_vowel_count)