import pytest
import requests


@pytest.fixture(scope="session")
def api_base_url():
    return "https://book-club.qa.guru/api/v1"


@pytest.fixture(scope="session")
def clubs_endpoint(api_base_url):
    return f"{api_base_url}/clubs/"


@pytest.fixture(scope="session")
def reviews_endpoint(api_base_url):
    return f"{api_base_url}/clubs/reviews/"