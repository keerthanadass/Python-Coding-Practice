date = input()

day = int(date[:2])
month = int(date[3:])
days = [31, 28, 31, 30, 31, 30,
        31, 31, 30, 31, 30, 31]

if month < 1 or month > 12:
    print("Invalid Date")

elif day < 1 or day > days[month - 1]:
    print("Invalid Date")

else:
    total = day

    for i in range(month - 1):
        total += days[i]

    weekdays = ["Thursday", "Friday", "Saturday",
                "Sunday", "Monday", "Tuesday", "Wednesday"]

    weekday = weekdays[(total - 1) % 7]

    if weekday == "Saturday" or weekday == "Sunday":
        status = "Holiday"
    else:
        status = "Working"

    print(weekday, "Day", total, status)
