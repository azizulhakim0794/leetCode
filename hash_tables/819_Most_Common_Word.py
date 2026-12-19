# python3 819_Most_Common_Word.py

paragraph = "Bob hit a ball, the hit BALL flew far after it was hit."
banned = ["hit"]
paragraph = "a b.b"
banned = []
# Output: "ball"
# Explanation: 
# "hit" occurs 3 times, but it is a banned word.
# "ball" occurs twice (and no other word does), so it is the most frequent non-banned word in the paragraph. 
# Note that words in the paragraph are not case sensitive,
# that punctuation is ignored (even if adjacent to words, such as "ball,"), 
# and that "hit" isn't the answer even though it occurs more because it is banned.
import string
words = (paragraph.lower()
         .replace(",", " ")
         .replace(".", " ")
         .replace("!", " ")
         .replace("?", " ")
         .split())
count = {}
max_freq = 0
ans_word = ''

for i in range(len(words)):
    word = words[i].strip(string.punctuation)
    print(word)
    if word not in banned:
        count[word] = count.get(word, 0) + 1

for word, freq in count.items():
    if freq > max_freq:
        max_freq = freq
        ans_word = word


print(f"get output {ans_word}")