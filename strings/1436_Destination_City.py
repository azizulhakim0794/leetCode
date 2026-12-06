# python3 1436_Destination_City.py

paths = [["London","New York"],["New York","Lima"],["Lima","Sao Paulo"]]
# paths = [["pYyNGfBYbm","wxAscRuzOl"],["kzwEQHfwce","pYyNGfBYbm"]]
# paths = [["B","C"],["D","B"],["C","A"]]
# Output: "Sao Paulo" 

start_citys = set()
distint_citys = set()

for i in range(len(paths)):
    for j in range(len(paths[i])):
        start_citys.add(paths[i][0])
        distint_citys.add(paths[i][1])


for city in distint_citys:
    if city not in start_citys:
        print(city)

# print(start_citys, distint_citys)