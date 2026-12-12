"""Login tokens for the demo app."""

import jwt

SECRET = "demo-only-secret"


def make_token(user):
    token = jwt.encode({"user": user}, SECRET, algorithm="HS256")
    return token.decode() if isinstance(token, bytes) else token


def read_token(token):
    return jwt.decode(token, SECRET, algorithms=["HS256"])["user"]
