import datetime
#today's date/time
today = datetime.datetime.now()
print(f"Today's date/time: {today}")
formatted = today.strftime("%d %B %Y, %H:%M")
print(f"Formatted: {formatted}")
border = ("-" *24)
print(border)

#creating my birthdate
birthdate = datetime.date(1993, 11, 18)
print(f"My birthdate: {birthdate}")
print(border)

#checking deadline
deadline = today + datetime.timedelta(days=2)
print(f"Deadline(2 days): {deadline}")
print(border)

import os

#checking whether directory exist
directory = "Check.py"
if not os.path.exists(directory):
    os.makedirs(directory)
    print("Directory created successfully")
else:
    print("Directory already exist")



