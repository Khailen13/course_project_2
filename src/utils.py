import re
import textwrap


from vacancy import Vacancy

vacancy_1 = Vacancy(
    "1Python 1Python 1Python 1Python 1Python 1Python 1Python 1Python 1Python 1Python 1Python 1Python 1Python 1Python 1Python 1Python 1Python 1Python 1Python 1Python 1Python ",
    "https://hh.ru/vacancy/1",
    "100000",
    "первое",
)
vacancy_2 = Vacancy("2Java-Разработчик", "https://hh.ru/vacancy/2", "200000", "второе")
vacancy_3 = Vacancy("3Python-Разработчик", "https://hh.ru/vacancy/3", "300000", "третье")
vacancies_list = [vacancy_1, vacancy_2, vacancy_3]


def filter_vacancies(vacancies_list: list, filter_words: list) -> list:
    """Фильтрует список вакансий по условию наличия хотя бы одного из ключевых слов в имени или требовании вакансии"""

    filter_vacancies_list = []
    for vacancy in vacancies_list:
        for word in filter_words:
            if (word in vacancy.name or word in vacancy.requirement) and vacancy not in filter_vacancies_list:
                filter_vacancies_list.append(vacancy)
    return filter_vacancies_list


def get_vacancies_by_salary(vacancies_list: list, salary_range: str) -> list:
    """Фильтрует список вакансий по условию соответствия зарплаты входному диапазону.
    Если зарплата вакансии указана в виде диапазона,
    используется среднее арифметическое значение крайних значений этого диапазона."""

    number_pattern = re.compile(r"\d+(?:\.\d+)?")
    salary_extreme_values = re.findall(number_pattern, salary_range)
    salary_start, salary_stop = salary_extreme_values
    ranged_vacancies_list = [
        vacancy for vacancy in vacancies_list if float(salary_start) <= vacancy <= float(salary_stop)
    ]
    print([vacancy.salary_in_rubles for vacancy in vacancies_list if True])
    return ranged_vacancies_list


def sort_vacancies(vacancies_list: list) -> list:
    """Сортирует список вакансий по убыванию зарплаты (среднего значения для зарплаты в виде диапазона)"""

    sorted_vacancies = sorted(vacancies_list, key=lambda vacancy: vacancy, reverse=True)
    return sorted_vacancies


def get_top_vacancies(vacancies_list: list, top_n: int) -> list:
    """Выводит top_n вакансий по зарплате"""

    top_n_vacancies = vacancies_list[0 : min(len(vacancies_list), top_n)]
    return top_n_vacancies


def print_vacancies(vacancies_list: list) -> None:
    """Выводит top_n вакансий по зарплате"""

    wrapper = textwrap.TextWrapper(width=119)
    output_data = "Список вакансий\n\n"
    position = 1
    for vacancy in vacancies_list:

        name = "\n".join(line for line in wrapper.wrap(vacancy.name))
        requirement = "\n".join(line for line in wrapper.wrap(vacancy.requirement))

        output_data = (
            output_data
            + f"№{position}. {name}\nСсылка на вакансию: {vacancy.url}\nЗаработная плата: {vacancy.salary_in_rubles}\nТребования: {requirement}\n\n"
        )
        position += 1
    print(output_data)
