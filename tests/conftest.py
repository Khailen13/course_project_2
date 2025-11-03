import pytest

from src.vacancy import Vacancy


@pytest.fixture()
def vacancy1():
    vacancy = Vacancy("Python-разработчик", "https://hh.ru/vacancy/1", "100 000 руб.", "...python...")
    return vacancy


@pytest.fixture()
def vacancy2():
    vacancy = Vacancy("Java-разработчик", "https://hh.ru/vacancy/2", "150 000 руб.", "...java..")
    return vacancy


@pytest.fixture()
def vacancy3():
    vacancy = Vacancy("Backend-разработчик", "https://hh.ru/vacancy/3", "100 000 - 200 000 руб.", "...python...")
    return vacancy


@pytest.fixture()
def vacancy4():
    vacancy = Vacancy("Python-разработчик", "https://hh.ru/vacancy/4", "250000 руб.", "java")
    return vacancy


@pytest.fixture
def currency_rates_response() -> dict:
    """Стоимость валют"""

    response = {
        "Date": "2025-10-25T11:30:00+03:00",
        "PreviousDate": "2025-10-24T11:30:00+03:00",
        "PreviousURL": "daily_json.js",
        "Timestamp": "2025-10-24T20:00:00+03:00",
        "Valute": {
            "USD": {
                "ID": "R01235",
                "NumCode": "840",
                "CharCode": "USD",
                "Nominal": 1,
                "Name": "Доллар США",
                "Value": 80.9713,
                "Previous": 81.269,
            },
            "EUR": {
                "ID": "R01239",
                "NumCode": "978",
                "CharCode": "EUR",
                "Nominal": 1,
                "Name": "Евро",
                "Value": 94.082,
                "Previous": 94.3889,
            },
        },
    }
    return response


@pytest.fixture
def some_currency_rates(currency_rates_response) -> str:
    """Стоимость валют"""

    currency_rates = currency_rates_response["Valute"]
    return currency_rates


@pytest.fixture
def vacancy_dict_1() -> dict:
    """Вакансия в виде словаря"""

    vacancy = {
        "name": "Вакансия 1",
        "alternate_url": "https://hh.ru/vacancy/1",
        "salary": {"from": 10000, "to": 20000, "currency": "RUR"},
        "snippet": {"requirement": "Требование 1"},
    }
    return vacancy


@pytest.fixture
def vacancy_dict_2() -> dict:
    """Вакансия в виде словаря"""

    vacancy = {
        "name": "Вакансия 2",
        "alternate_url": "https://hh.ru/vacancy/2",
        "salary": {"from": 20000, "to": 30000, "currency": "RUR"},
        "snippet": {"requirement": "Требование 2"},
    }
    return vacancy


@pytest.fixture
def vacancy_blank() -> dict:
    """Вакансия в виде словаря"""

    vacancy = {
        "name": None,
        "alternate_url": None,
        "salary": {"from": None, "to": None, "currency": None},
        "snippet": {"requirement": None},
    }
    return vacancy
