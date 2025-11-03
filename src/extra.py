import json
import os
import re

from file_actions import JSONSaver

from api import HeadHunterAPI
from vacancy import Vacancy

hh_ans = HeadHunterAPI()
vacancies = hh_ans.get_vacancies("Python")
obj_list = Vacancy.cast_to_object_list(vacancies)
index = 4
#
name = obj_list[index].name
salary = obj_list[index].salary_in_rubles
url = obj_list[index].url
print(f"name: {name} | url: {url} | salary: {salary}")
print(vacancies[index])
print(obj_list[index].avg_salary())

# vacancy_1 = Vacancy("Разработчик1", "https://hh.ru/vacancy/1", "100000", "requirement")
#
# vacancy_2 = Vacancy("Разработчик2", "https://hh.ru/vacancy/2", "200000", "requirement")
# vacancy_3 = Vacancy("Разработчик3", "https://hh.ru/vacancy/3", "300000", "requirement")

# print(vacancy_1.__class__.__name__ == "Vacancy")
# json_saver = JSONSaver()
# json_saver.add_vacancy(vacancy_1)
# json_saver.add_vacancy(vacancy_2)
# json_saver.add_vacancy(vacancy_3)
# print(json_saver.get_vacancies())
# json_saver.delete_vacancy(vacancy_2)
# print(json_saver.get_vacancies())

# salary1 = 100000
# salary2 = "100 000.50"
# salary = salary1
# исключение пробелов, нижнего подчеркивания и валюты 'руб.'
# salary = re.sub(r"[ _]|(руб.?)", "", str(salary))
# number_pattern = re.compile(r"\d+(?:\.\d+)?")
# number_range_pattern = re.compile(r"\d+(?:\.\d+)?-\d+(?:\.\d+)?")
#
# if re.fullmatch(number_range_pattern, salary):
#     salary_extreme_values = re.findall(number_pattern, salary)
#     salary_start = salary_extreme_values[0]
#     salary_stop = salary_extreme_values[1]
#     salary_start = f"{float(salary_start):_}".replace("_", " ")
#     salary_stopp = f"{float(salary_stop):_}.".replace("_", " ")
#     print(f"{salary_start} - {salary_stop} руб.")
# elif re.fullmatch(number_pattern, salary):
#     salary = f"{float(salary):_}".replace("_", " ")
#     print(f"{salary} руб.")
# else:
#     raise TypeError("Зарплата должна быть в виде положительного числа или диапазона.")


# salary_numbers = re.findall(r"(\d+(?:\.\d+)?)|(\d+(?:\.\d+)?-\d+(?:\.\d+)?)", salary)
# salary_numbers = re.findall(r"\d+(?:\.\d+)?", salary)
# print(salary_numbers)


# print(salary)

# исключение всех символов за исключением цифр, точек и дефиса
# salary_important = re.findall(r'[\d\.]', salary_sep)
# print(salary_important)


# salary_pattern = re.compile(r"(\d+(?:\.\d+)?)|(\d+(?:\.\d+)? ?- ?\d+(?:\.\d+)?)")
# if re.fullmatch(salary_pattern, salary_str):
