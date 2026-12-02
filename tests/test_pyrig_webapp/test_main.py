"""Test module."""

from concurrent.futures import ThreadPoolExecutor, as_completed
from http import HTTPStatus

import pytest
import reflex as rx
import requests

from pyrig_webapp import main
from pyrig_webapp.main import index


def test_docstring() -> None:
    """Test function."""
    assert main.__doc__ == """Project entry point."""


def test_index() -> None:
    """Test function."""
    assert isinstance(index(), rx.Component)


@pytest.mark.filterwarnings("ignore::urllib3.exceptions.InsecureRequestWarning")
def test_web_app_site() -> None:
    """Test concurrent requests to the web app."""
    ip = "92.6.170.134"
    http_url = f"http://{ip}"
    https_url = f"https://{ip}"

    total = 20
    num_http = int(total * 0.2)
    num_https = total - num_http
    urls = [http_url] * num_http + [https_url] * num_https
    with ThreadPoolExecutor() as executor:
        responses = [
            executor.submit(requests.get, url, timeout=60, verify=False) for url in urls
        ]
        for response in as_completed(responses):
            assert response.result().status_code == HTTPStatus.OK
