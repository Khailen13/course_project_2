from src.utils import filter_vacancies, get_top_vacancies, get_vacancies_by_salary, sort_vacancies


def test_utils_filter_vacancies(vacancy1, vacancy2, vacancy3, vacancy4):
    """Проверка фильтрации списка вакансий по ключевым словам"""

    vacancies_list = [vacancy1, vacancy2, vacancy3, vacancy4]

    filter_words = ["разработчик"]
    filtered_vacancies_list = filter_vacancies(vacancies_list, filter_words)
    assert filtered_vacancies_list == vacancies_list

    filter_words = ["python"]
    filtered_vacancies_list = filter_vacancies(vacancies_list, filter_words)
    assert len(filtered_vacancies_list) == 3
    assert vacancies_list[0] in vacancies_list
    assert vacancies_list[1] in vacancies_list
    assert vacancies_list[2] in vacancies_list

    filter_words = ["perl"]
    filtered_vacancies_list = filter_vacancies(vacancies_list, filter_words)
    assert not filtered_vacancies_list

    filter_words = ["Python", "java"]
    filtered_vacancies_list = filter_vacancies(vacancies_list, filter_words)
    assert filtered_vacancies_list == vacancies_list


def test_utils_vacancies_by_salary(vacancy1, vacancy2, vacancy3, vacancy4):
    """Проверка фильтрации по зарплате"""

    vacancies_list = [vacancy1, vacancy2, vacancy3, vacancy4]

    salary_range = "50000-300000"
    ranged_vacancies_list = get_vacancies_by_salary(vacancies_list, salary_range)
    assert ranged_vacancies_list == vacancies_list

    salary_range = "50000-60000"
    ranged_vacancies_list = get_vacancies_by_salary(vacancies_list, salary_range)
    assert not ranged_vacancies_list

    salary_range = "150000 - 150000"
    ranged_vacancies_list = get_vacancies_by_salary(vacancies_list, salary_range)
    assert len(ranged_vacancies_list) == 2
    assert vacancy2 in ranged_vacancies_list
    assert vacancy3 in ranged_vacancies_list


def test_utils_sort_vacancies(vacancy1, vacancy2, vacancy4):
    """Проверка сортировки по зарплате"""

    vacancies_list = [vacancy1, vacancy2, vacancy4]
    sorted_vacancies_list = sort_vacancies(vacancies_list)
    assert sorted_vacancies_list[0] == vacancy4
    assert sorted_vacancies_list[1] == vacancy2
    assert sorted_vacancies_list[2] == vacancy1


def test_utils_get_top_vacancies(vacancy1, vacancy2, vacancy4):
    """Проверка среза списка"""

    vacancies_list = [vacancy1, vacancy2, vacancy4]
    top_n = 2
    sorted_vacancies_list = sort_vacancies(vacancies_list)
    top_n_vacancies = get_top_vacancies(sorted_vacancies_list, top_n)
    assert top_n_vacancies == sorted_vacancies_list[0:top_n]
