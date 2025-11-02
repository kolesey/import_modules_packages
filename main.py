from datetime import date, timedelta
from dateutil import parser as dtparser

from application.db.people import get_employees
from application.salary import calculate_salary

def next_day(date_):
    """
    Функция вычисляет следующий день за введенным
    :param date_: дата для которой нужно вычислить следующий день
    :return: дата, которая идет следом за введенной
    """
    date_obj = dtparser.parse(date_)
    date_obj += timedelta(days=1)
    return date_obj.strftime('%Y-%m-%d')

if __name__ == '__main__':
    print(f'Сегодня: {date.today()}')
    print(f'Завтра: {next_day(str(date.today()))}')
    calculate_salary('John', get_employees('John'), 20)
