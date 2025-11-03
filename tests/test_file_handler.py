import json
from unittest.mock import mock_open, patch

from src.file_handler import JSONFileHandler


def test_json_file_handler_get_vacancies_error():
    """Попытка получения данных файла при его отсутствии"""

    JSONFileHandler().remove_database()
    assert JSONFileHandler().get_vacancies() == []


def test_json_file_handler_get_vacancies_success():
    """Проверка возврата содержимого при открытии файла"""

    some_data = {"Key": "Value"}
    some_data_json = json.dumps(some_data)
    mock_data = mock_open(read_data=some_data_json)
    with patch("builtins.open", mock_data):
        assert JSONFileHandler().get_vacancies() == some_data


def test_json_file_handler_add_vacancy(vacancy1, vacancy2):
    """Проверка добавления записей вакансий"""

    # Удаление файла вакансий
    JSONFileHandler().remove_database()

    # Добавление первой вакансии
    JSONFileHandler().add_vacancy(vacancy1)
    vacancies_list = JSONFileHandler().get_vacancies()
    assert len(vacancies_list) == 1

    # Добавление второй вакансии
    JSONFileHandler().add_vacancy(vacancy2)
    vacancies_list = JSONFileHandler().get_vacancies()
    assert len(vacancies_list) == 2

    # Повторное добавление первой вакансии
    JSONFileHandler().add_vacancy(vacancy1)
    vacancies_list = JSONFileHandler().get_vacancies()
    assert len(vacancies_list) == 2
    vacancy_1, vacancy_2 = vacancies_list
    assert vacancy_1["name"] == "Python-разработчик"
    assert vacancy_1["url"] == "https://hh.ru/vacancy/1"
    assert vacancy_1["salary"] == "100000 руб."
    assert vacancy_1["requirement"] == "...python..."
    assert vacancy_2["name"] == "Java-разработчик"
    assert vacancy_2["url"] == "https://hh.ru/vacancy/2"
    assert vacancy_2["salary"] == "150000 руб."
    assert vacancy_2["requirement"] == "...java.."


def test_json_file_handler_delete_vacancy(vacancy1, vacancy2):
    """Проверка удаления записи вакансий"""

    # Удаление файла вакансий
    JSONFileHandler().remove_database()

    # Добавление данных двух вакансий
    JSONFileHandler().add_vacancy(vacancy1)
    JSONFileHandler().add_vacancy(vacancy2)
    vacancies_list = JSONFileHandler().get_vacancies()
    assert len(vacancies_list) == 2

    # Удаление первой вакансии
    JSONFileHandler().delete_vacancy(vacancy1)
    vacancies_list = JSONFileHandler().get_vacancies()
    assert len(vacancies_list) == 1
    vacancy_2 = vacancies_list[0]
    assert vacancy_2["name"] == "Java-разработчик"
    assert vacancy_2["url"] == "https://hh.ru/vacancy/2"
    assert vacancy_2["salary"] == "150000 руб."
    assert vacancy_2["requirement"] == "...java.."
