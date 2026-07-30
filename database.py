"""
database.py
------------------------------------------------------------
WHY THIS FILE EXISTS (this trips up a lot of Flask beginners):

Flask-SQLAlchemy works through one shared object, usually called
`db`. You create it ONCE, and then:
  - models.py uses `db.Model` and `db.Column` to define tables.
  - app.py uses `db.init_app(app)` to connect that object to our
    actual Flask application.
  - routes.py / services.py use `db.session` to run queries.

The tricky part: models.py needs `db`, and app.py needs `db` too,
but models.py and app.py should NOT import each other directly
(that creates a "circular import" - a chicken-and-egg problem that
crashes with a confusing ImportError).

The standard fix is exactly what we're doing here: put `db` in its
OWN small file with no other project imports. Every other file
imports `db` FROM this file, and nothing circular happens.
"""

from flask_sqlalchemy import SQLAlchemy

# This single line creates the ORM ("Object-Relational Mapper")
# object. Think of `db` as the toolbox that lets us write Python
# classes (in models.py) instead of raw SQL, and have SQLAlchemy
# translate our Python code into SQL behind the scenes.
db = SQLAlchemy()


def init_db(app):
    """
    Connects our `db` toolbox to the actual Flask app, and creates
    any database tables that don't exist yet.

    Parameters
    ----------
    app : Flask
        The Flask application instance created in app.py.

    What db.init_app(app) actually does:
        Flask-SQLAlchemy needs to know which app it's working
        with (mainly so it can read app.config["SQLALCHEMY_DATABASE_URI"]
        that we set up in config.py). This line wires the two
        together.

    What db.create_all() actually does:
        Looks at every model class defined in models.py (Company,
        Brand, ...) and, for any table that doesn't already exist
        in MySQL, runs the equivalent of a `CREATE TABLE ...`
        statement for it. If a table already exists, it leaves it
        alone - it will NOT delete your data or update columns on
        an existing table (for real schema changes later, a
        proper migration tool like Flask-Migrate/Alembic is the
        production-grade approach; create_all() is perfect for
        getting a fresh project running quickly, which is exactly
        our situation right now).
    """
    db.init_app(app)

    # `app.app_context()` exists because Flask-SQLAlchemy needs to
    # know "which app am I working for right now?" before it will
    # let us touch the database. Talking to the database OUTSIDE
    # of a `with app.app_context():` block is the single most
    # common beginner error in Flask + SQLAlchemy - if you ever see
    # the error "RuntimeError: No application context", this is
    # what's missing.
    with app.app_context():
        db.create_all()
