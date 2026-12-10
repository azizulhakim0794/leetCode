# python3 2574_Left_and_Right_Sum_Differences.py
nums = [10,4,8,3]
# Output: [15,1,11,22]
# Explanation: The array leftSum is [0,10,14,22] and the array rightSum is [15,11,3,0].
# The array answer is [|0 - 15|,|10 - 11|,|14 - 3|,|22 - 0|] = [15,1,11,22].

leftSum = [0]
rightSum = [0]
results = []
for i in range(len(nums)-1):
    leftSum.append((nums[i]) + leftSum[i])
    rightSum.append(nums[len(nums) - i-1] + rightSum[i])

for i in range(len(leftSum)):
    results.append(abs(leftSum[i] - rightSum[len(rightSum) - i-1]))

print(results)