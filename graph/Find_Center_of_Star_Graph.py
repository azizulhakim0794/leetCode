# python3 Find_Center_of_Star_Graph.py

edges = [[1,2],[2,3],[4,2]]

first_item = edges[0][0]
        # second_item = edges[0][1]
first_count = 0
        # second_count = 0
for arr_item in edges:
    if first_item in arr_item:
        first_count+=1
            # if second_item in arr_item:
            #     second_count+=1
        
if first_count == len(edges):
    print( first_item)
else :
    print( edges[0][1])