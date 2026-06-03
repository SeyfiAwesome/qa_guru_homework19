import requests
import pytest
from jsonschema import validate
from schemas.review_detail_schema import review_detail_schema


class TestReviewDetails:

    @pytest.mark.api
    def test_review_detail_status(self, reviews_endpoint):
        list_response = requests.get(reviews_endpoint)
        reviews_list = list_response.json()

        if not reviews_list['results']:
            pytest.skip("Нет доступных отзывов для теста")

        review_id = reviews_list['results'][0]['id']
        response = requests.get(f"{reviews_endpoint}{review_id}/")

        assert response.status_code == 200, f"Ожидался 200, получен {response.status_code}"

        review_data = response.json()
        validate(instance=review_data, schema=review_detail_schema)

        print(f"\n✓ Детальная информация для отзыва {review_id} получена")

    @pytest.mark.api
    def test_review_detail_by_identifier(self, reviews_endpoint):
        list_response = requests.get(reviews_endpoint)
        reviews_list = list_response.json()

        if not reviews_list['results']:
            pytest.skip("Нет доступных отзывов для теста")

        first_review = reviews_list['results'][0]
        target_id = first_review['id']

        response = requests.get(f"{reviews_endpoint}{target_id}/")

        assert response.status_code == 200, f"Ожидался 200, получен {response.status_code}"

        review_data = response.json()
        validate(instance=review_data, schema=review_detail_schema)

        assert review_data["id"] == target_id, f"ID должен быть {target_id}"
        assert review_data["club"] == first_review["club"], "Club ID не совпадает"
        assert review_data["user"]["id"] == first_review["user"]["id"], "ID пользователя не совпадает"
        assert review_data["user"]["username"] == first_review["user"]["username"], "Имя пользователя не совпадает"
        assert review_data["readPages"] == first_review["readPages"], "Количество прочитанных страниц не совпадает"

        print(f"\n✓ Отзыв с ID {target_id} найден, все данные валидны")