from src.excel_file_handler import ExcelFileHandler


def test_excel_file_handler_get_vacancies_error():
    """Попытка получения данных файла при его отсутствии"""

    ExcelFileHandler().remove_database()
    assert ExcelFileHandler().get_vacancies().empty


def test_json_file_handler_add_vacancy(vacancy1, vacancy2):
    """Проверка добавления записей вакансий"""

    # Удаление файла вакансий
    ExcelFileHandler().remove_database()

    # Добавление первой вакансии
    ExcelFileHandler().add_vacancy(vacancy1)
    vacancies_df = ExcelFileHandler().get_vacancies()
    assert vacancies_df.shape[0] == 1

    # Добавление второй вакансии
    ExcelFileHandler().add_vacancy(vacancy2)
    vacancies_df = ExcelFileHandler().get_vacancies()
    assert vacancies_df.shape[0] == 2

    # Повторное добавление первой вакансии
    ExcelFileHandler().add_vacancy(vacancy1)
    vacancies_df = ExcelFileHandler().get_vacancies()
    assert vacancies_df.shape[0] == 2
    assert vacancies_df["name"][0] == "Python-разработчик"
    assert vacancies_df["url"][0] == "https://hh.ru/vacancy/1"
    assert vacancies_df["salary"][0] == "100000 руб."
    assert vacancies_df["requirement"][0] == "...python..."
    assert vacancies_df["name"][1] == "Java-разработчик"
    assert vacancies_df["url"][1] == "https://hh.ru/vacancy/2"
    assert vacancies_df["salary"][1] == "150000 руб."
    assert vacancies_df["requirement"][1] == "...java.."


#


def test_json_file_handler_delete_vacancy(vacancy1, vacancy2):
    """Проверка удаления записи вакансий"""

    # Удаление файла вакансий
    ExcelFileHandler().remove_database()

    # Добавление данных двух вакансий
    ExcelFileHandler().add_vacancy(vacancy1)
    ExcelFileHandler().add_vacancy(vacancy2)
    vacancies_df = ExcelFileHandler().get_vacancies()
    assert vacancies_df.shape[0] == 2

    # Удаление первой вакансии
    ExcelFileHandler().delete_vacancy(vacancy1)
    vacancies_df = ExcelFileHandler().get_vacancies()
    assert vacancies_df.shape[0] == 1
    assert vacancies_df["name"][0] == "Java-разработчик"
    assert vacancies_df["url"][0] == "https://hh.ru/vacancy/2"
    assert vacancies_df["salary"][0] == "150000 руб."
    assert vacancies_df["requirement"][0] == "...java.."
