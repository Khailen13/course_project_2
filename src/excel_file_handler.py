import os

import pandas as pd

from src.file_handler import FileHandler
from src.vacancy import Vacancy


class ExcelFileHandler(FileHandler):
    """Класс для сохранения информации о вакансиях в JSON-файл."""

    def __init__(self):
        root_dir_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.__file_path = os.path.join(str(root_dir_path), "data", "vacancies.xlsx")

    def get_vacancies(self):
        """Метод получения данных из файла"""

        try:
            return pd.read_excel(self.__file_path, index_col=0)
        except FileNotFoundError:
            return pd.DataFrame()

    def add_vacancy(self, vacancy: Vacancy) -> None:
        """Метод добавления данных вакансии в файл"""

        vacancies = self.get_vacancies()
        if vacancy.__class__.__name__ == "Vacancy":
            vacancy_is_in_database = self.search_vacancy_in_local_database(vacancy)["found"]
            if not vacancy_is_in_database:

                vacancy_df = pd.DataFrame(
                    {
                        "name": [vacancy.name],
                        "url": [vacancy.url],
                        "salary": [vacancy.salary_in_rubles],
                        "requirement": [vacancy.requirement],
                    }
                )
                if vacancies.empty:
                    vacancies = vacancy_df
                else:
                    vacancies = pd.concat([vacancies, vacancy_df]).reset_index(drop=True)
                vacancies.to_excel(self.__file_path)

    def delete_vacancy(self, vacancy: Vacancy) -> None:
        """Метод удаления данных вакансии из файла"""

        vacancies = self.get_vacancies()
        if vacancy.__class__.__name__ == "Vacancy":
            vacancy_in_database_info = self.search_vacancy_in_local_database(vacancy)
            vacancy_is_in_database = vacancy_in_database_info["found"]
            if vacancy_is_in_database:
                vacancy_index = vacancy_in_database_info["vacancy_index"]
                vacancies.drop(vacancy_index, inplace=True)
                vacancies.reset_index(drop=True, inplace=True)
                vacancies.to_excel(self.__file_path)

    def search_vacancy_in_local_database(self, input_vacancy: Vacancy) -> dict:
        """Ищет входную вакансию в файле с вакансиями,
        возвращает словарь с информацией о наличии вакансии и позиции в списке"""

        vacancies = self.get_vacancies()
        input_vacancy_df = pd.DataFrame(
            {
                "name": [input_vacancy.name],
                "url": [input_vacancy.url],
                "salary": [input_vacancy.salary_in_rubles],
                "requirement": [input_vacancy.requirement],
            }
        )
        found_vacancy = False
        vacancy_index = 0
        for index, row in vacancies.iterrows():
            if not found_vacancy:
                if (vacancies.iloc[[index], :].reset_index(drop=True)).equals(input_vacancy_df.reset_index(drop=True)):
                    found_vacancy = True
                    vacancy_index = index
        vacancy_index = vacancy_index if found_vacancy else None
        vacancy_in_database_info = {"found": found_vacancy, "vacancy_index": vacancy_index}
        return vacancy_in_database_info

    def remove_database(self):
        """Удаляет файл с вакансиями"""

        try:
            os.remove(self.__file_path)
        except FileNotFoundError:
            print("Файл отсутствует.")
