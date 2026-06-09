import pytest
import requests


@pytest.fixture(scope="session")
def api_session():
    """
    Фикстура для создания и закрытия HTTP-сессии.
    """
    session = requests.Session()
    yield session
    session.close()


@pytest.fixture(scope="session")
def base_url():
    """
    Фикстура для базового URL тестируемого API.
    """
    return "https://jsonplaceholder.typicode.com"