import pytest
import requests
from jsonschema import validate

from schemas.club_detail_schema import club_detail_schema


class TestClubDetails:

    @pytest.mark.api
    def test_club_detail_status(self, clubs_endpoint):
        club_id = 1
        response = requests.get(f"{clubs_endpoint}{club_id}")

        assert response.status_code == 200

        club_data = response.json()
        validate(instance=club_data, schema=club_detail_schema)

        print(f"\n✓ Детальная информация для клуба {club_id} получена")

    @pytest.mark.api
    def test_club_detail_by_identifier(self, clubs_endpoint):
        target_id = 1
        response = requests.get(f"{clubs_endpoint}{target_id}/")

        assert response.status_code == 200

        club_data = response.json()
        validate(instance=club_data, schema=club_detail_schema)

        assert club_data["id"] == target_id, f"ID клуба должен быть {target_id}, получен {club_data['id']}"

        print(f"\n✓ Клуб с ID {target_id} найден и данные валидны")
