import os
import pytest
import requests


@pytest.fixture(scope="session")
def SesionAPI():
    BaseUrl = os.getenv("SNIPEIT_BASE_URL", "http://localhost:8000")
    Token = os.getenv("SNIPEIT_API_TOKEN")

    if not Token:
        pytest.fail("No se encontro la variable SNIPEIT_API_TOKEN.")

    Sesion = requests.Session()
    Sesion.headers.update({
        "Authorization": f"Bearer {Token}",
        "Accept": "application/json",
        "Content-Type": "application/json"
    })

    Sesion.BaseUrl = BaseUrl
    return Sesion
