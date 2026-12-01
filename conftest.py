import random
import string
from datetime import date, timedelta
from uuid import uuid4

import pytest


def generate_random_string(length):
    return "".join(random.choice(string.ascii_lowercase) for _ in range(length))


@pytest.fixture
def courier_credentials():
    return {
        "login": generate_random_string(10),
        "password": generate_random_string(10),
    }


@pytest.fixture
def courier_payload(courier_credentials):
    return {**courier_credentials, "firstName": generate_random_string(10)}


@pytest.fixture
def order_payload():
    return {
        "firstName": "Тест",
        "lastName": "Самокат",
        "address": "Москва, Тверская, 1",
        "metroStation": "4",
        "phone": "+7 000 000 00 00",
        "rentTime": 1,
        "deliveryDate": (date.today() + timedelta(days=1)).isoformat(),
        "comment": f"scooter-qa-{uuid4().hex}",
    }
