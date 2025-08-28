import datetime

now = datetime.datetime.now()
formatted_date = now.strftime("%A, %B %D, %Y")
formatted_time = now.strftime("%I: %M %p")

print("Today's date is:", formatted_date)
print("The current time is:", formatted_time)