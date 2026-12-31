from datetime import date, timedelta
import calendar

def to_number(day):
    return int(day.strftime("%Y%m%d"))

def this_month(today):
    start = today.replace(day=1)
    return to_number(start), to_number(today)

def last_month(today):
    first_of_this_month = today.replace(day=1)
    end = first_of_this_month - timedelta(days=1)
    start = end.replace(day=1)
    return to_number(start), to_number(end)

def month_range(year, month):
    last_day = calendar.monthrange(year, month)[1]
    return to_number(date(year, month, 1)), to_number(date(year, month, last_day))

def find_range(question, today):
    q = question.lower()
    if "last month" in q:
        return last_month(today)
    if "this month" in q:
        return this_month(today)
    for number in range (1, 13):
        name = calendar.month_name[number].lower()
        if f"in {name}" in q:
            year = today.year
            if number > today.month:
                year = year - 1
            return month_range(year, number)
    return None, None
if __name__ == "__main__":
    today = date(2026, 12, 30)
    print(find_range("what did I write in November?", today))
    print(find_range("what did I write in November?", date(2027, 1, 10)))