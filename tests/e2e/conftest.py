import os
import subprocess
import time

import pytest


BASE_URL = os.environ.get("BASE_URL", "http://localhost:5000")


def pytest_configure(config):
    config.addinivalue_line("markers", "e2e: end-to-end browser tests")


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL
