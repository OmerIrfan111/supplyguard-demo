from app.tokens import make_token, read_token
from app.users import add_user, connect, find_user


def test_token_round_trip():
    assert read_token(make_token("ali")) == "ali"


def test_users_are_stored():
    db = connect()
    add_user(db, "musa", "pw")
    assert find_user(db, "musa") == "musa"
    assert find_user(db, "nobody") is None


def test_certificates_are_found():
    import os

    from app.remote import trusted_certificates

    assert os.path.exists(trusted_certificates())
