# python3 278_First_Bad_Version.py
n = 5
bad = 4

# last_item = 0

left = 1
right = n

while left < right:

    mid = (left + right) // 2

    if isBadVersion(mid):
        # Update right

        right = mid
      

    else:
        # Update left
        left = mid + 1

print( left)
# return ( left)