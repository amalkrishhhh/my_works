days = int(input("Enter number of days: "))

years = days // 365
remaining_days = days % 365

months = remaining_days // 30
days = remaining_days % 30

print("Years:", years)
print("Months:", months)
print("Days:", days)
