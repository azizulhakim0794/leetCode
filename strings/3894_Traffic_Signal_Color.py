# python3 3894_Traffic_Signal_Color.py
timer = 60

# Output: "Red"

# Explanation:

# Since timer = 60, and 30 < timer <= 90, the answer is "Red".

if timer == 0:
    #  the signal is "Green"
    print("Green")
elif timer == 30:
    #  the signal is "Orange"
    print("Orange")
elif 30 < timer <= 90:
    print("Red")
    #  the signal is "Red"
else:
    print("Invalid")