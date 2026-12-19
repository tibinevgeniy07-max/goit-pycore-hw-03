
from datetime import datetime, date 

def get_days_from_today(date_str):
    da_te = datetime.strptime(date_str, "%Y-%m-%d").date()
    today_date = date.today()
    count_days = today_date - da_te
    count_days = count_days.days

    return count_days


date_str = str(input("Напишіть дату за заданим форматом ('YYYY-MM-DD): -> "))
print(get_days_from_today(date_str))



