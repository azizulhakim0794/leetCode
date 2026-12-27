# python3 657_Robot_Return_to_Origin.py
moves = "LL"

count = (0,0)

x, y = count

for char in moves:

    if char == "U":
        x += 1
    elif char == "D":
        x -= 1
    elif char == "L":
        y += 1
    elif char == "R":
        y -= 1

count = (x, y)

if count == (0,0):
    print(True)
else:
    print(False)