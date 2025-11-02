def calculate_salary(name, salary, days):
    if salary is not None:
        print(f'Зарплата {name} за {days} дней - {salary * days}')
    else:
        print('Работник не найден')