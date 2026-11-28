import pytest

from utils.api_client import ApiClient
from utils.config import API_BASE_URL, BOOKER_BASE_URL


@pytest.fixture
def api():
    client = ApiClient(API_BASE_URL)
    yield client
    client.close()


@pytest.fixture
def booker():
    client = ApiClient(BOOKER_BASE_URL)
    yield client
    client.close()
