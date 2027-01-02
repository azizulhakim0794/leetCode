# python3 1796_Second_Largest_Digit_in_a_String.py
s = "dfa12321afd"
# Output: 2
# Explanation: The digits that appear in s are [1, 2, 3]. The second largest digit is 2.


nums = []

for char in set(s):
    if char.isdigit():
        nums.append(int(char))

print(sorted(nums, reverse=True)[0])

if len(nums)<= 1:
    print(-1)
else:
    print(sorted(nums, reverse=True)[1])