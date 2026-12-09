# python3 1732_Find_the_Highest_Altitude.py
gain = [-5,1,5,0,-7]
# Output: 1
# Explanation: The altitudes are [0,-5,-4,1,1,-6]. The highest is 1.
# prefix_sum 

results = [0]

for i in range(len(gain)):
    results.append(results[i]+ gain[i])

print(max(results))