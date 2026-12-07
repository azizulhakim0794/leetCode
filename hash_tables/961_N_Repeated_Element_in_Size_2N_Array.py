# python3 961_N_Repeated_Element_in_Size_2N_Array.py

nums = [1,2,3,3]
# Output: 3

ans_len = int(len(nums) / 2)

count = {}

for num in nums:
    count[num] = count.get(num, 0)+1

for item, freq in count.items():
    if freq == ans_len:
        print(freq , item)
