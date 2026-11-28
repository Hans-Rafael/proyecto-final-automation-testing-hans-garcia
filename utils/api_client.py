"""Cliente HTTP sobre requests.Session que registra cada petición y respuesta."""
import logging

import requests

from utils.config import TIMEOUT

log = logging.getLogger("api")


class ApiClient:
    def __init__(self, base_url):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({"Accept": "application/json"})

    def request(self, method, path, **kwargs):
        url = f"{self.base_url}{path}"
        log.info("%s %s", method, url)
        response = self.session.request(method, url, timeout=TIMEOUT, **kwargs)
        log.info("Respuesta %s en %.2f s", response.status_code, response.elapsed.total_seconds())
        return response

    def get(self, path, **kwargs):
        return self.request("GET", path, **kwargs)

    def post(self, path, **kwargs):
        return self.request("POST", path, **kwargs)

    def delete(self, path, **kwargs):
        return self.request("DELETE", path, **kwargs)

    def close(self):
        self.session.close()
