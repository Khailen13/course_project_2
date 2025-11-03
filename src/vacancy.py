import re

import requests


class Vacancy:
    """Класс для работы с вакансиями"""

    __slots__ = ["name", "url", "salary_in_rubles", "requirement"]

    def __init__(self, name, url, salary_in_rubles, requirement):
        """Инициализация атрибутов"""

        self.name = name if name else "Без наименования"
        self.requirement = requirement if requirement else "Требования не указаны"
        try:
            self.url = self.__url_validation(url)
        except ValueError:
            self.url = "Некорректная ссылка на вакансию hh.ru"
        try:
            self.salary_in_rubles = self.__salary_validation(salary_in_rubles)
        except ValueError:
            self.salary_in_rubles = "0 руб."

    def __lt__(self, other):
        """Проверка условия: (зарплата_1 < зарплата_2) или (зарплата_1 < число)"""

        other_avg_salary = self.__check_other_type(other)
        return self.avg_salary() < other_avg_salary

    def __le__(self, other):
        """Проверка условия: (зарплата_1 <= зарплата_2) или (зарплата_1 <= число)"""

        other_avg_salary = self.__check_other_type(other)
        return self.avg_salary() <= other_avg_salary

    def __gt__(self, other):
        """Проверка условия: (зарплата_1 > зарплата_2) или (зарплата_1 > число)"""

        other_avg_salary = self.__check_other_type(other)
        return self.avg_salary() > other_avg_salary

    def __ge__(self, other):
        """Проверка условия: (зарплата_1 >= зарплата_2) или (зарплата_1 >= число)"""

        other_avg_salary = self.__check_other_type(other)
        return self.avg_salary() >= other_avg_salary

    def __salary_validation(self, salary):
        """Проверка соответствия входной записи зарплаты одному из видов:
        - положительного целого числа
        - положительного числа с плавающей точкой
        - диапазона положительных чисел 'число - число'
        Перед проверкой исключаются пробелы, знаки подчеркивания и сочетания (руб./руб)"""

        # Входная запись после исключения лишних символов: пробелов, нижнего подчеркивания и сочетания 'руб.'
        salary = re.sub(r"[ _]|(руб.?)", "", str(salary))

        # Регулярные выражения для положительного числа и диапазона положительных чисел
        number_pattern = re.compile(r"\d+(?:\.\d+)?")
        number_range_pattern = re.compile(r"\d+(?:\.\d+)?-\d+(?:\.\d+)?")

        # Проверка соответствия записи зарплаты диапазону
        if re.fullmatch(number_range_pattern, salary):

            # Начало и конец диапазона
            salary_extreme_values = re.findall(number_pattern, salary)
            salary_start, salary_stop = salary_extreme_values

            return f"{salary_start} - {salary_stop} руб."

        # Проверка соответствия записи числу
        elif re.fullmatch(number_pattern, salary):
            return f"{salary} руб."

        # При несоответствующем виде записи
        else:
            raise ValueError("Зарплата должна быть в виде положительного числа или диапазона.")

    def __url_validation(self, url) -> str:
        """Проверка формата ссылки вакансии"""

        url_pattern = re.compile(r"https://hh.ru/vacancy/\d+")
        if re.fullmatch(url_pattern, str(url)):
            return str(url)
        else:
            raise ValueError("Cсылка не соответствует формату ссылки вакансии hh.ru")

    def avg_salary(self) -> float:
        """Выдает среднее значение зарплаты:
        - при значении salary '10000'       --> 10000
        - при значении salary '10000-20000' --> 15000"""

        number_pattern = re.compile(r"\d+(?:\.\d+)?")
        salary_values = re.findall(number_pattern, self.salary_in_rubles)
        if len(salary_values) == 1:
            salary_avg = float(salary_values[0])
        else:
            salary_avg = sum(float(value) for value in salary_values) / 2
        return salary_avg

    def __check_other_type(self, other) -> int | float:
        """Проверка соответствия типа other int, float или Vacancy"""

        if not isinstance(other, (int, float, Vacancy)):
            raise TypeError("Операнд справа должен иметь один из типов: int, float, Vacancy.")
        other_avg_salary = other.avg_salary() if isinstance(other, Vacancy) else other
        return other_avg_salary

    @classmethod
    def cast_to_object_list(cls, vacancies: list) -> list:

        # Получение курса валют для перевода зарплат в руб.
        currency_rates = cls.get_currency_rates()

        # Формирование списка объектов вакансий
        objects_list = []
        if vacancies:
            for vacancy in vacancies:

                # Имя и ссылка
                name = vacancy.get("name")
                url = vacancy.get("alternate_url")

                # Крайние значения диапазона зарплаты и валюта
                salary_start = cls.get_nested_dictionary_value(vacancy, ["salary", "from"])
                salary_stop = cls.get_nested_dictionary_value(vacancy, ["salary", "to"])
                salary_currency_original = cls.get_nested_dictionary_value(vacancy, ["salary", "currency"])

                # Перевод зарплаты в рубли
                if salary_currency_original not in ["RUR", None]:
                    currency_value = cls.get_nested_dictionary_value(
                        currency_rates, [salary_currency_original, "Value"]
                    )
                    currency_nominal = cls.get_nested_dictionary_value(
                        currency_rates, [salary_currency_original, "Nominal"]
                    )
                    currency_rate = currency_value / currency_nominal if currency_value and currency_nominal else None
                    salary_start = round((salary_start * currency_rate), 2) if salary_start and currency_rate else None
                    salary_stop = round((salary_stop * currency_rate), 2) if salary_stop and currency_rate else None

                # Запись зарплаты
                if salary_start and salary_stop:
                    salary = f"{salary_start} - {salary_stop} руб."
                elif salary_start:
                    salary = f"{salary_start} руб."
                elif salary_stop:
                    salary = f"{salary_stop} руб."
                else:
                    salary = "0"

                # Требования
                requirement = cls.get_nested_dictionary_value(vacancy, ["snippet", "requirement"])

                # Формирования объекта класса Vacancy и добавление к списку объектов
                vacancy_obj = cls(name, url, salary, requirement)
                objects_list.append(vacancy_obj)

        return objects_list

    @staticmethod
    def get_currency_rates():
        """Выдает список словарей с курсами валют пользователя из API ЦБ РФ"""

        url = "https://www.cbr-xml-daily.ru//daily_json.js"
        response = requests.get(url)
        currency_rates = {}
        if response.status_code == 200:
            currency_rates = response.json().get("Valute")
        currency_rates = currency_rates if currency_rates else {}
        return currency_rates

    @staticmethod
    def get_nested_dictionary_value(dictionary: dict, consecutive_keys_list: list) -> int | float | str | None:
        """Выдает значение в многоуровневом словаре по последовательности ключей"""

        value = None
        if type(dictionary) is dict and type(consecutive_keys_list) is list:
            nested_dictionary = dictionary
            get_next = True
            key_index = 0

            while get_next and key_index <= len(consecutive_keys_list) - 1:
                try:
                    value = nested_dictionary.get(consecutive_keys_list[key_index])
                    if value:
                        nested_dictionary = value
                        key_index += 1
                    else:
                        get_next = False
                except AttributeError:
                    get_next = False
                    value = None
        return value
