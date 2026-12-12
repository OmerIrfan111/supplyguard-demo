"""Fetches a user's avatar from another service."""

import certifi
import requests


def avatar(url):
    return requests.get(url, timeout=5, verify=certifi.where()).content


def trusted_certificates():
    return certifi.where()
