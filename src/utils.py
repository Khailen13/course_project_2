import re
import textwrap


def filter_vacancies(vacancies_list: list, filter_words: list) -> list:
    """Фильтрует список вакансий по условию наличия хотя бы одного из ключевых слов в имени или требовании вакансии"""

    filtered_vacancies_list = []
    for vacancy in vacancies_list:
        for word in filter_words:
            if word.lower() in vacancy.name.lower() or word.lower() in vacancy.requirement.lower():
                if vacancy not in filtered_vacancies_list:
                    filtered_vacancies_list.append(vacancy)
    return filtered_vacancies_list


def get_vacancies_by_salary(vacancies_list: list, salary_range: str) -> list:
    """Фильтрует список вакансий по условию соответствия зарплаты входному диапазону.
    Если зарплата вакансии указана в виде диапазона,
    используется среднее арифметическое значение крайних значений диапазона."""

    salary_range = salary_range.replace("_", "")

    number_pattern = re.compile(r"\d+(?:\.\d+)?")
    salary_extreme_values = re.findall(number_pattern, salary_range)
    salary_start, salary_stop = salary_extreme_values
    ranged_vacancies_list = [
        vacancy for vacancy in vacancies_list if float(salary_start) <= vacancy <= float(salary_stop)
    ]
    return ranged_vacancies_list


def sort_vacancies(vacancies_list: list) -> list:
    """Сортирует список вакансий по убыванию зарплаты (среднего значения для зарплаты в виде диапазона)"""

    sorted_vacancies = sorted(vacancies_list, key=lambda vacancy: vacancy, reverse=True)
    return sorted_vacancies


def get_top_vacancies(vacancies_list: list, top_n: int) -> list:
    """Возвращает top_n вакансий по зарплате"""

    top_n_vacancies = vacancies_list[0 : min(len(vacancies_list), top_n)]
    return top_n_vacancies


def print_vacancies(vacancies_list: list) -> None:
    """Выводит top_n вакансий по зарплате"""

    wrapper = textwrap.TextWrapper(width=80)
    output_data = "Список вакансий\n\n"
    position = 1
    for vacancy in vacancies_list:
        name = "\n".join(line for line in wrapper.wrap(vacancy.name))
        requirement = "\n".join(line for line in wrapper.wrap(vacancy.requirement))
        output_data = (
            output_data + f"№{position}. {name}\nСсылка:{vacancy.url}\n"
            f"Зарплата: {vacancy.salary_in_rubles}\nТребования: {requirement}\n\n"
        )
        position += 1
    print(output_data)
