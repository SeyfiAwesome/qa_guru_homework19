import pytest
import requests
from jsonschema import validate

from schemas.club_schema import club_list_schema


class TestClubList:

    @pytest.fixture(scope="class")
    def first_club(self, clubs_endpoint):
        response = requests.get(clubs_endpoint)
        data = response.json()
        if data['results']:
            return data['results'][0]
        return None

    @pytest.mark.api
    def test_clubs_endpoint(self, clubs_endpoint):
        response = requests.get(clubs_endpoint)

        assert response.status_code == 200, f"Ожидался 200, получен {response.status_code}"

        response_data = response.json()
        validate(instance=response_data, schema=club_list_schema)
        print("\n✓ API клубов работает корректно")

    @pytest.mark.api
    def test_search_club_by_book_title(self, clubs_endpoint, first_club):
        if not first_club:
            pytest.skip("Нет доступных клубов для теста поиска")

        search_query = first_club['bookTitle']
        response = requests.get(f"{clubs_endpoint}?search={search_query}")

        assert response.status_code == 200

        response_data = response.json()
        validate(instance=response_data, schema=club_list_schema)

        assert len(response_data['results']) > 0, "Поиск не вернул результатов"

        first_result = response_data['results'][0]
        assert first_result['bookTitle'] == first_club['bookTitle'], \
            f"Ожидалось '{first_club['bookTitle']}', получено '{first_result['bookTitle']}'"
        assert first_result['bookAuthors'] == first_club['bookAuthors'], \
            f"Ожидался автор '{first_club['bookAuthors']}', получен '{first_result['bookAuthors']}'"

        print(f"\n✓ Поиск клуба по названию '{search_query}' работает")

    @pytest.mark.api
    def test_default_page_size(self, clubs_endpoint):
        response = requests.get(clubs_endpoint)

        assert response.status_code == 200

        response_data = response.json()
        validate(instance=response_data, schema=club_list_schema)

        items_count = len(response_data['results'])
        assert items_count > 0, "Список клубов не должен быть пустым"
        print(f'\n✓ Получено {items_count} записей (страница не пуста)')
