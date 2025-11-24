# app.py
print("Welcome to my Python program!")
# asking for user input
hours = input("How many hours did you work today?")
# make numbers for calculation
try:
    hours = float(hours)
except ValueError:
    print("Please enter a valid number for hours worked.")
    exit()
# calculate weekly hours
weekly_hours = hours * 5
# Display the results
print(f"You are on track to work {weekly_hours:.1f} hours this week.")
