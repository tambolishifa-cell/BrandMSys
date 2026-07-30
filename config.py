"""
config.py
------------------------------------------------------------
WHAT THIS FILE IS FOR (read this first if you're new to Flask):

Every real application needs "settings" - things like the database
password, or a secret key used for security. We NEVER want to
hard-code these values directly inside our application logic,
because:

  1. Different environments need different settings.
     Your laptop (development) uses a different database than
     the real server (production) will.

  2. Secrets (like passwords) should never be typed directly into
     code that gets shared/committed to Git. Anyone who sees the
     code would see the password too.

The standard fix: read settings from ENVIRONMENT VARIABLES instead
of hard-coding them. An environment variable is just a named value
that lives outside your Python code, in your operating system or in
a ".env" file. We use `os.environ.get("NAME", "fallback")` so that:
  - If the environment variable IS set, we use it.
  - If it's NOT set, we fall back to a safe default for local dev.

We use python-dotenv (`load_dotenv()`) so that during local
development you can put your settings in a plain text file called
`.env` (see .env.example below) instead of typing
`export DB_PASSWORD=...` in your terminal every time.
"""

import os
from dotenv import load_dotenv

# load_dotenv() looks for a file named ".env" in the project folder
# and loads any KEY=VALUE lines from it into os.environ, as if you
# had typed them into your terminal. This call is safe to leave in
# even if no .env file exists - it just does nothing in that case.
load_dotenv()


class Config:
    """
    Config holds every setting our Flask app needs.

    Flask has a built-in convention: if you do `app.config.from_object(Config)`,
    Flask will read every UPPERCASE class attribute below and load it
    into app.config. That's the only reason these are written in
    ALL_CAPS - it's a Flask requirement, not just a style choice.
    """

    # ------------------------------------------------------------
    # SECRET_KEY
    # Flask uses this internally to cryptographically sign things
    # like session cookies, so users can't tamper with them. In a
    # real deployment this MUST be a long random string kept secret
    # (set it via an environment variable) - the fallback below is
    # only OK for local development on your own machine.
    # ------------------------------------------------------------
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key-change-me")

    # ------------------------------------------------------------
    # DATABASE CONNECTION SETTINGS
    # We read each piece (host, port, username, password, db name)
    # separately, then combine them into one "connection string"
    # (SQLALCHEMY_DATABASE_URI) that SQLAlchemy understands.
    #
    # Format of a MySQL connection string:
    #   mysql+pymysql://<username>:<password>@<host>:<port>/<database>
    #
    # "pymysql" is the specific MySQL driver we installed
    # (see requirements.txt) - it's the library that actually
    # knows how to talk to MySQL over the network in Python.
    # ------------------------------------------------------------
    DB_HOST = os.environ.get("DB_HOST", "localhost")
    DB_PORT = os.environ.get("DB_PORT", "3306")
    DB_USER = os.environ.get("DB_USER", "root")
    DB_PASSWORD = os.environ.get("DB_PASSWORD", "root")
    DB_NAME = os.environ.get("DB_NAME", "brand_management_db")

    SQLALCHEMY_DATABASE_URI = (
        f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )

    # SQLAlchemy has an optional feature that tracks every change to
    # objects so it can send "an object changed" events. We don't
    # use that feature, and it costs extra memory, so we turn it
    # off. Flask-SQLAlchemy will print a warning until you set this
    # explicitly - this line silences that warning.
    SQLALCHEMY_TRACK_MODIFICATIONS = False
