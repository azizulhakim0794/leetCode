# python3 2643_Row_With_Maximum_Ones.py
mat = [
    [0, 0],
    [0, 0],
    [0, 0]
]
# mat = [[0,0],[1,1],[0,0]]
# Output: [1,2]
# Explanation: The row indexed 1 has the maximum count of ones (2). So the answer is [1,2].

result = []
count = 0

for i in range(len(mat)):
    temp = 0
    for j in range(len(mat[i])):
        if mat[i][j] == 1:
            temp+=1
    if temp > count:
        count = temp
        result = [i, count]
    if result == []:
        result = [0,0]

    
        
print(result)