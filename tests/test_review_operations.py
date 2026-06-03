import requests
import pytest
from jsonschema import validate
from schemas.review_list_schema import review_list_schema


class TestReviewList:

    @pytest.fixture(scope="class")
    def existing_reviews(self, reviews_endpoint):
        response = requests.get(reviews_endpoint)
        if response.status_code == 200:
            data = response.json()
            return data['results'] if data['results'] else []
        return []

    @pytest.mark.api
    def test_reviews_endpoint_status(self, reviews_endpoint):
        response = requests.get(reviews_endpoint)

        assert response.status_code == 200, f"Ожидался 200, получен {response.status_code}"

        reviews_data = response.json()
        validate(instance=reviews_data, schema=review_list_schema)

        print("\n✓ API отзывов работает корректно")

    @pytest.mark.api
    def test_filter_reviews_by_club(self, reviews_endpoint, existing_reviews):
        if not existing_reviews:
            pytest.skip("Нет доступных отзывов для теста фильтрации")

        target_club_id = existing_reviews[0]['club']
        response = requests.get(f"{reviews_endpoint}?club={target_club_id}")

        assert response.status_code == 200, f"Ожидался 200, получен {response.status_code}"

        reviews_data = response.json()
        validate(instance=reviews_data, schema=review_list_schema)

        assert len(reviews_data['results']) > 0, "Фильтрация не вернула результатов"

        for review in reviews_data['results'][:3]:  # Проверяем первые 3
            assert review['club'] == target_club_id, \
                f"Club ID должен быть {target_club_id}, получен {review['club']}"

        print(f"\n✓ Фильтрация отзывов по club={target_club_id} работает")

    @pytest.mark.api
    def test_response_headers_presence(self, reviews_endpoint):
        response = requests.get(reviews_endpoint)

        required_headers = ["Date", "Content-Type", "Connection"]

        for header in required_headers:
            assert header in response.headers, f"Отсутствует обязательный заголовок: {header}"

        print("\n✓ Все обязательные заголовки присутствуют")

    @pytest.mark.api
    def test_review_response_structure(self, reviews_endpoint, existing_reviews):
        if not existing_reviews:
            pytest.skip("Нет доступных отзывов для проверки структуры")

        response = requests.get(reviews_endpoint)
        assert response.status_code == 200

        response_data = response.json()

        assert "count" in response_data, "Отсутствует поле count"
        assert "results" in response_data, "Отсутствует поле results"
        assert isinstance(response_data["count"], int), "count должен быть числом"
        assert isinstance(response_data["results"], list), "results должен быть списком"

        print("\n✓ Структура ответа API корректна")