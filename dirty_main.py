import datetime
from application.salary import *
from application.db.people import *


if __name__ == '__main__':
    print(f"Дата из dirty_main: {datetime.date.today()}")
    calculate_salary()
    get_employees()