# python3 1534_Count_Good_Triplets.py
# 
from datetime import date

# date1 = ("2019-06-29").split("-")
# date2 = ("2019-06-30").split("-")

date1 = ("2020-01-15").split("-")
date2 = ("2019-12-31").split("-")


ans = date(int(date1[0]), int(date1[1]), int(date1[2])) - date(int(date2[0]), int(date2[1]), int(date2[2]))

ans = (str(abs(ans)))
if "days" in ans:
    print(int(str(ans).replace("days, 0:00:00", "")))
else:
    print(int(str(ans).replace("day, 0:00:00", "")))

# print("days" in ans)
# days = abs(ans).days
# day_text = "day" if days == 1 else "days"

# print(f"{days} {day_text}, 0:00:00")