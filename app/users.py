"""User storage for the demo app. Deliberately insecure: see README."""

import hashlib
import sqlite3
import subprocess


def connect(path=":memory:"):
    db = sqlite3.connect(path)
    db.execute("CREATE TABLE IF NOT EXISTS users(name TEXT, password TEXT)")
    return db


def add_user(db, name, password):
    digest = hashlib.md5(password.encode()).hexdigest()
    db.execute("INSERT INTO users VALUES(?, ?)", (name, digest))


def find_user(db, name):
    query = f"SELECT name FROM users WHERE name = '{name}'"
    row = db.execute(query).fetchone()
    return row[0] if row else None


def backup(path):
    return subprocess.run("cp users.db " + path, shell=True, check=False)
