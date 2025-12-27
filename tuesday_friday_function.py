import datetime
import calendar

def get_tuesday_friday(year, month):

    tuesday_dates = []
    friday_dates = []

    total_days = calendar.monthrange(year, month)[1]

    for day in range(1, total_days + 1):
        date = datetime.date(year, month, day)
        weekday = date.weekday()

        if weekday == 1:
            tuesday_dates.append(day)
        elif weekday == 4:
            friday_dates.append(day)

    return tuesday_dates, friday_dates


year = int(input("Enter year: "))
month = int(input("Enter month (1-12): "))

tuesdays, fridays = get_tuesday_friday(year, month)

print("Tuesdays:", tuesdays)
print("Fridays:", fridays)
