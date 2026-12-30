from datetime import date, timedelta

def to_number(day):
    return int(day.strftime("%Y%m%d"))

def last_month(today):
    first_of_this_month = today.replace(day=1)
    end = first_of_this_month - timedelta(days=1)
    start = end.replace(day=1)
    return to_number(start), to_number(end)


if __name__ == "__main__":
    print(last_month(date.today()))
    print(last_month(date(2027, 1, 10)))