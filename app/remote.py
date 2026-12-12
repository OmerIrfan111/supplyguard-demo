"""Fetches a user's avatar from another service."""

import requests


def avatar(url):
    return requests.get(url, timeout=5).content
