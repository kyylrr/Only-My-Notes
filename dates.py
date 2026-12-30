from datetime import date, timedelta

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

def find_range(question, today):
    q = question.lower()
    if "last month" in q:
        return last_month(today)
    if "this month" in q:
        return this_month(today)
    return None, None
if __name__ == "__main__":
    today = date(2026, 12, 30)
    print(find_range("pricing last month", today))
    print(find_range("What did I write THIS month?", today))
    print(find_range("Why do AI models make things up?", today))