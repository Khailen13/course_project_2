from unittest.mock import Mock, patch

import pytest

from src.vacancy import Vacancy


def test_vacancy_init_wo_exceptions():
    """Проверка успешной инициализации при отсутствии исключений"""

    vacancy_data = ["Вакансия: ...", "https://hh.ru/vacancy/123", 100000, "Требования: ..."]
    name, url, salary_in_rubles, requirement = vacancy_data
    vacancy = Vacancy(name, url, salary_in_rubles, requirement)
    assert vacancy.name == name
    assert vacancy.url == url
    assert vacancy.salary_in_rubles == "100000 руб."
    assert vacancy.requirement == requirement


def test_vacancy_no_name():
    """Проверка инициализации наименования вакансии при пустом вводе"""

    vacancy_data = [None, "https://hh.ru/vacancy/123", 100000, "Требования: ..."]
    name, url, salary_in_rubles, requirement = vacancy_data
    vacancy = Vacancy(name, url, salary_in_rubles, requirement)
    assert vacancy.name == "Без наименования"


def test_vacancy_no_requirement():
    """Проверка инициализации требований вакансии при пустом вводе"""

    vacancy_data = ["Вакансия: ...", "https://hh.ru/vacancy/123", 100000, ""]
    name, url, salary_in_rubles, requirement = vacancy_data
    vacancy = Vacancy(name, url, salary_in_rubles, requirement)
    assert vacancy.requirement == "Требования не указаны"


def test_vacancy_url_validation():
    """Проверка валидации ссылки на вакансию"""

    url_incorrect_1 = "incorrect url"
    vacancy_1 = Vacancy("Вакансия: ...", url_incorrect_1, 100000, "Требования: ...")
    assert vacancy_1.url == "Некорректная ссылка на вакансию hh.ru"

    url_incorrect_2 = "https://hh.ru/no_vacancy"
    vacancy_2 = Vacancy("Вакансия: ...", url_incorrect_2, 100000, "Требования: ...")
    assert vacancy_2.url == "Некорректная ссылка на вакансию hh.ru"

    url_incorrect_3 = "https://hh.ru/vacancy/no_digits"
    vacancy_3 = Vacancy("Вакансия: ...", url_incorrect_3, 100000, "Требования: ...")
    assert vacancy_3.url == "Некорректная ссылка на вакансию hh.ru"

    url_correct = "https://hh.ru/vacancy/1234567890"
    vacancy_4 = Vacancy("Вакансия: ...", url_correct, 100000, "Требования: ...")
    assert vacancy_4.url == url_correct


@pytest.mark.parametrize("correct_salary_input", [1000, "1000", "1 000", "1_000", "1000 руб.", "1000руб."])
def test_vacancy_salary_successful_validation_int(correct_salary_input):
    """Проверка метода валидации зарплаты вакансии при целочисленном значении"""

    vacancy = Vacancy("Вакансия: ...", "https://hh.ru/vacancy/0", correct_salary_input, "Требования: ...")
    assert vacancy.salary_in_rubles == "1000 руб."


@pytest.mark.parametrize("correct_salary_input", [1000.13, "1000.13", "1 000.13", "1_000.13", "1000.13 руб."])
def test_vacancy_salary_successful_validation_float(correct_salary_input):
    """Проверка метода валидации зарплаты вакансии при числе с плавающей точкой"""

    vacancy = Vacancy("Вакансия: ...", "https://hh.ru/vacancy/0", correct_salary_input, "Требования: ...")
    assert vacancy.salary_in_rubles == "1000.13 руб."


@pytest.mark.parametrize("correct_salary_input", ["1000-2000", "1 000 - 2 000", "1000 - 2000 руб."])
def test_vacancy_salary_successful_validation_range(correct_salary_input):
    """Проверка метода валидации зарплаты вакансии при воде диапазона"""

    vacancy = Vacancy("Вакансия: ...", "https://hh.ru/vacancy/0", correct_salary_input, "Требования: ...")
    assert vacancy.salary_in_rubles == "1000 - 2000 руб."


@pytest.mark.parametrize("incorrect_salary_input", [-100000, "-10000", "1000 неруб.", "от 1000 до 2000"])
def test_vacancy_salary_unsuccessful_validation(incorrect_salary_input):
    """Проверка метода валидации зарплаты вакансии при некорректном вводе"""

    vacancy = Vacancy("Вакансия: ...", "https://hh.ru/vacancy/0", incorrect_salary_input, "Требования: ...")
    assert vacancy.salary_in_rubles == "0 руб."


@pytest.mark.parametrize("salary, avg_salary", [("1000 руб.", 1000), ("1000 - 2000 руб.", 1500)])
def test_vacancy_avg_salary(salary, avg_salary):
    """Проверка метода получения среднего значения зарплаты"""

    vacancy = Vacancy("Вакансия: ...", "https://hh.ru/vacancy/0", salary, "Требования: ...")
    assert vacancy.avg_salary() == avg_salary


def test_vacancy_comparison(vacancy1, vacancy2, vacancy3):
    """Проверка магических методов сравнения"""

    assert vacancy2 >= vacancy1
    assert not vacancy2 <= vacancy1
    assert vacancy2 > vacancy1
    assert not vacancy2 < vacancy1

    assert vacancy2 >= vacancy3
    assert vacancy2 <= vacancy3
    assert not vacancy2 < vacancy3
    assert not vacancy2 > vacancy3


def test_vacancy_get_nested_dictionary_value(vacancy1):
    """Проверка извлечения данных из словаря"""

    dictionary = {"1": {"1-1": {"1-1-1": "value_1"}}}

    # успешное извлечение по последнему ключу
    consecutive_keys_list_1 = ["1", "1-1", "1-1-1"]
    assert vacancy1.get_nested_dictionary_value(dictionary, consecutive_keys_list_1) == "value_1"

    # успешное извлечение по предпоследнему ключу
    consecutive_keys_list_2 = ["1", "1-1"]
    assert vacancy1.get_nested_dictionary_value(dictionary, consecutive_keys_list_2) == {"1-1-1": "value_1"}

    # попытка извлечения при меньшем уровне ключей в словаре, чем в списке
    consecutive_keys_list_2 = ["1", "1-1", "1-1-1", "1-1-1-1"]
    assert not vacancy1.get_nested_dictionary_value(dictionary, consecutive_keys_list_2)

    # при отсутствии одного из ключей
    incorrect_keys = ["1", "2-1"]
    assert not vacancy1.get_nested_dictionary_value(dictionary, incorrect_keys)

    # при пустом исходном словаре
    keys = ["1"]
    assert not vacancy1.get_nested_dictionary_value([], keys)

    # при пустом списке ключей
    keys = []
    assert not vacancy1.get_nested_dictionary_value(dictionary, keys)


def test_vacancy_get_currency_rates_success(currency_rates_response, some_currency_rates):
    """Проверка успешного выполнения"""

    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = currency_rates_response
    with patch("requests.get", return_value=mock_response):
        result = Vacancy.get_currency_rates()
        assert result == some_currency_rates


def test_vacancy_get_currency_rates_error(currency_rates_response, some_currency_rates):
    """Проверка при ошибке запроса"""

    mock_response = Mock()
    mock_response.status_code = 400
    with patch("requests.get", return_value=mock_response):
        result = Vacancy.get_currency_rates()
        assert not result


def test_vacancy_cast_to_object_list_1(vacancy_dict_1, vacancy_dict_2):
    """Проверка формирования списка объектов"""

    vacancies_list_of_dict = [vacancy_dict_1, vacancy_dict_2]
    vacancies_list_of_obj = Vacancy.cast_to_object_list(vacancies_list_of_dict)

    assert len(vacancies_list_of_obj) == 2
    vacancy_obj_1, vacancy_obj_2 = vacancies_list_of_obj
    assert type(vacancy_obj_1) is Vacancy
    assert vacancy_obj_1.name == "Вакансия 1"
    assert vacancy_obj_1.url == "https://hh.ru/vacancy/1"
    assert vacancy_obj_1.salary_in_rubles == "10000 - 20000 руб."
    assert vacancy_obj_1.requirement == "Требование 1"
    assert type(vacancy_obj_2) is Vacancy
    assert vacancy_obj_2.name == "Вакансия 2"
    assert vacancy_obj_2.url == "https://hh.ru/vacancy/2"
    assert vacancy_obj_2.salary_in_rubles == "20000 - 30000 руб."
    assert vacancy_obj_2.requirement == "Требование 2"


def test_vacancy_cast_to_object_list_2():
    """Проверка при пустом списке вакансий"""

    vacancies_list_of_dict = []
    vacancies_list_of_obj = Vacancy.cast_to_object_list(vacancies_list_of_dict)
    assert not vacancies_list_of_obj


def test_vacancy_cast_to_object_list_3(vacancy_blank):
    """Проверка при отсутствии значений в словаре вакансии"""

    vacancies_list_of_dict = [vacancy_blank]
    vacancies_list_of_obj = Vacancy.cast_to_object_list(vacancies_list_of_dict)
    assert len(vacancies_list_of_obj) == 1
    vacancy_obj = vacancies_list_of_obj[0]

    assert type(vacancy_obj) is Vacancy
    assert vacancy_obj.name == "Без наименования"
    assert vacancy_obj.url == "Некорректная ссылка на вакансию hh.ru"
    assert vacancy_obj.salary_in_rubles == "0 руб."
    assert vacancy_obj.requirement == "Требования не указаны"
