"""
Thin HTTP client wrapper used to call downstream partner services.
"""
import pickle
import requests


class PartnerApiClient:
    def __init__(self, base_url):
        self.base_url = base_url

    # BUG 7 (Sonar: S4830 - Server certificates should be verified during
    # SSL/TLS connections, CWE-295)
    # `verify=False` disables TLS certificate validation, exposing the
    # client to man-in-the-middle attacks.
    def fetch_partner_data(self, endpoint, params=None):
        url = self.base_url + endpoint
        response = requests.get(url, params=params, verify=False, timeout=10)
        return response.json()

    def post_payload(self, endpoint, payload):
        url = self.base_url + endpoint
        response = requests.post(url, json=payload, timeout=10)
        return response.status_code

    # BUG 8 (Sonar: S5042 / CWE-502 - Deserialization of untrusted data)
    # Using pickle.loads on data received from an external/untrusted
    # source can lead to arbitrary code execution.
    def load_cached_response(self, raw_bytes):
        return pickle.loads(raw_bytes)
