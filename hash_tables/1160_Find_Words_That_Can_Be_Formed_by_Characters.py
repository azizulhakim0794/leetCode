# python3 1160_Find_Words_That_Can_Be_Formed_by_Characters.py

words = ["cat","bt","hat","tree"]
chars = "atach"
# Output: 6
words = ["hello","world","leetcode"]
chars = "welldonehoneyr"

chats_count = {}
total_word_count = 0

for char in chars:
    chats_count[char] = chats_count.get(char, 0)+1



for i in range(len(words)):
    count = {}
    is_valid = True 

    for j in range(len(words[i])):
        count[words[i][j]] = count.get(words[i][j], 0) + 1

    for item, frqe in count.items():
        if item not in chats_count:
            is_valid = False
            break

        elif frqe > chats_count[item]:
            is_valid = False
            break

    if is_valid:
        total_word_count += len(words[i])

print(total_word_count)


# total_word_count = 0

# for i in range(len(words)):
#     temp = 0
#     for j in range(len(words[i])):
#         if words[i][j] in chars:
#             temp += 1
#     if temp == len(words[i]):
#         total_word_count+= temp

# print(total_word_count)