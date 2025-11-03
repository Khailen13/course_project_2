import json
import os
from abc import ABC, abstractmethod

from src.vacancy import Vacancy


class FileHandler(ABC):
    """Абстрактный класс для выполнения действий с файлом вакансий"""

    @abstractmethod
    def __init__(self):
        pass

    @abstractmethod
    def add_vacancy(self, vacancy):
        pass

    @abstractmethod
    def get_vacancies(self):
        pass

    @abstractmethod
    def delete_vacancy(self, vacancy):
        pass


class JSONFileHandler(FileHandler):
    """Класс для сохранения информации о вакансиях в JSON-файл."""

    def __init__(self):
        root_dir_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.__file_path = os.path.join(str(root_dir_path), "data", "vacancies.json")

    def get_vacancies(self):
        """Метод получения данных из файла"""

        try:
            with open(self.__file_path, "r") as file:
                return json.load(file)
        except FileNotFoundError:
            return []

    def add_vacancy(self, vacancy: Vacancy) -> None:
        """Метод добавления данных вакансии в файл"""

        vacancies = self.get_vacancies()
        if vacancy.__class__.__name__ == "Vacancy":
            vacancy_is_in_database = self.search_vacancy_in_local_database(vacancy)["found"]
            if not vacancy_is_in_database:
                vacancy_data = dict()
                vacancy_data["name"] = vacancy.name
                vacancy_data["url"] = vacancy.url
                vacancy_data["salary"] = vacancy.salary_in_rubles
                vacancy_data["requirement"] = vacancy.requirement
                vacancies.append(vacancy_data)
                with open(self.__file_path, "w") as file:
                    json.dump(vacancies, file)

    def delete_vacancy(self, vacancy: Vacancy) -> None:
        """Метод удаления данных вакансии из файла"""

        vacancies = self.get_vacancies()
        if vacancy.__class__.__name__ == "Vacancy":
            vacancy_in_database_info = self.search_vacancy_in_local_database(vacancy)
            vacancy_is_in_database = vacancy_in_database_info["found"]
            if vacancy_is_in_database:
                vacancy_index = vacancy_in_database_info["vacancy_index"]
                del vacancies[vacancy_index]
                with open(self.__file_path, "w") as file:
                    json.dump(vacancies, file)

    def search_vacancy_in_local_database(self, input_vacancy: Vacancy) -> dict:
        """Ищет входную вакансию в файле с вакансиями,
        возвращает словарь с информацией о наличии вакансии и позиции в списке"""

        vacancies = self.get_vacancies()
        found_vacancy = False
        vacancy_index = -1
        for present_vacancy in vacancies:
            if not found_vacancy:
                names_match = present_vacancy["name"] == input_vacancy.name
                urls_match = present_vacancy["url"] == input_vacancy.url
                salaries_match = present_vacancy["salary"] == input_vacancy.salary_in_rubles
                requirements_match = present_vacancy["requirement"] == input_vacancy.requirement
                all_attributes_match = names_match and urls_match and salaries_match and requirements_match
                found_vacancy = all_attributes_match or found_vacancy
                vacancy_index += 1
        vacancy_index = vacancy_index if found_vacancy else None
        vacancy_in_database_info = {"found": found_vacancy, "vacancy_index": vacancy_index}
        return vacancy_in_database_info

    def remove_database(self):
        """Удаляет файл с вакансиями"""

        try:
            os.remove(self.__file_path)
        except FileNotFoundError:
            print("Файл отсутствует.")
