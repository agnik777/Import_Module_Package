from application import salary
from application.db import people
from datetime import date
from get_video import main_cap


if __name__ == '__main__':
    print(date.today())
    salary.calculate_salary()
    people.get_employees()

    # Запись видео с камеры
    main_cap()


