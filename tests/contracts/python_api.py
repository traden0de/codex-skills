"""Запускать отдельно от тестов установщика в окружении с тремя веб-стеками."""

import asyncio
import secrets
import sys
import unittest
from pathlib import Path

import django
from django.conf import settings
from httpx import ASGITransport, AsyncClient


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "skills/backend-python/assets/tasks"))

settings.configure(
    SECRET_KEY=secrets.token_urlsafe(32),
    ROOT_URLCONF="drf_adapter",
    ALLOWED_HOSTS=["testserver"],
    INSTALLED_APPS=["django.contrib.auth", "django.contrib.contenttypes", "rest_framework"],
    DATABASES={
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": ":memory:",
        },
    },
)

django.setup()

from django.test import Client

from fastapi_adapter import app
from flask_adapter import create_app


CASES = [
    ("1", 200, {"id": 1, "title": "Demo"}),
    ("2", 404, {"code": "task_not_found"}),
    ("0", 400, {"code": "invalid_id"}),
    ("01", 400, {"code": "invalid_id"}),
    ("1x", 400, {"code": "invalid_id"}),
    ("1000000000", 400, {"code": "invalid_id"}),
]


class TaskContract(unittest.TestCase):
    def check_api(self, client, read_json):
        for raw, status, expected in CASES:
            with self.subTest(task=raw):
                response = client.get(f"/tasks/{raw}")
                self.assertEqual(response.status_code, status)
                self.assertEqual(read_json(response), expected)

    def test_fastapi(self):
        async def run_cases():
            async with AsyncClient(
                transport=ASGITransport(app=app),
                base_url="http://testserver",
            ) as client:
                for raw, status, expected in CASES:
                    with self.subTest(task=raw):
                        response = await client.get(f"/tasks/{raw}")
                        self.assertEqual(response.status_code, status)
                        self.assertEqual(response.json(), expected)

        asyncio.run(run_cases())

    def test_flask(self):
        with create_app().test_client() as client:
            self.check_api(client, lambda response: response.get_json())

    def test_drf(self):
        self.check_api(Client(), lambda response: response.json())


if __name__ == "__main__":
    unittest.main()
