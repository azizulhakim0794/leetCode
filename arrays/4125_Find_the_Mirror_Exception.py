# python3 4125_Find_the_Mirror_Exception.py

nums = [19,18,18,18,91]

num = ''

ith_val = 0

for i in range(len(nums)):
    srt_nums = str(nums[i])
    num = ''
    for j in range(len(srt_nums)-1, -1,-1):
        print(srt_nums[j])
        num+= srt_nums[j][-1]
    if int(num) not in nums:
        print(num)
        ith_val = i
        break
