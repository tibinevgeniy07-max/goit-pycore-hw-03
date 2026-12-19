
from datetime import datetime, date 

def get_days_from_today(date_str):
    try:
        da_te = datetime.strptime(date_str, "%Y-%m-%d").date()
        today_date = date.today()
        count_days = today_date - da_te
        count_days = count_days.days

        return count_days
    except ValueError:
        print(f"Упссс. Ви написали дату {date_str} з неправильним форматом! Спробуйте ще раз.")


date_str = str(input("Напишіть дату за заданим форматом ('YYYY-MM-DD): -> "))
print(get_days_from_today(date_str))



