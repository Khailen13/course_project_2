from unittest.mock import Mock, patch

from src.api import HeadHunterAPI


def test_api_success():
    """Проверка формирования списка из 20 запросов"""

    hh_api = HeadHunterAPI()
    mock_response = Mock()
    mock_response.status_code = 200
    vacancy_data = {"name": "Вакансия"}
    mock_response.json.return_value = {"items": [vacancy_data]}
    with patch("requests.get", return_value=mock_response):
        result = hh_api.get_vacancies("keyword")
        expected = [vacancy_data for _ in range(20)]
        assert result == expected


def test_api_status_code():
    """Проверка ошибки в запросе"""

    hh_api = HeadHunterAPI()
    mock_response = Mock()
    mock_response.status_code = 400
    with patch("requests.get", return_value=mock_response):
        result = hh_api.get_vacancies("keyword")
        assert result == []
