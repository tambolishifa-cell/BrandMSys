"""
app.py
------------------------------------------------------------
This is the file you actually RUN (`python app.py`). It's the
"entry point" of the whole backend - everything else gets wired
together starting from here.

WHAT HAPPENS WHEN THIS FILE RUNS:
    1. We build a Flask application object.
    2. We load our settings from config.py into it.
    3. We connect the database (config.py + database.py + models.py
       all come together here).
    4. We start Flask's built-in web server so we can open the app
       in a browser.

We use a pattern called an "application factory": instead of
creating the Flask app directly at the top of the file, we wrap
that creation in a function, `create_app()`. This is the standard,
industry-recommended way to structure a Flask project, mainly
because it makes automated testing much easier later (tests can
call `create_app()` to get a fresh, isolated app instead of reusing
one shared global object).
"""

from flask import Flask, jsonify

from config import Config
from database import init_db


def create_app():
    """
    Builds and configures the Flask application.

    Returns
    -------
    Flask
        A fully configured Flask app, ready to run or to be
        imported by a test file.
    """

    # Flask needs to know where to find templates/ and static/
    # (both currently sit ONE FOLDER UP from backend/, per our
    # required project structure) - we point Flask at them
    # explicitly instead of relying on the default location.
    app = Flask(
        __name__,
        template_folder="../templates",
        static_folder="../static",
    )

    # Loads every UPPERCASE attribute from our Config class
    # (SECRET_KEY, SQLALCHEMY_DATABASE_URI, ...) into app.config,
    # which is just a dictionary Flask/extensions read settings from.
    app.config.from_object(Config)

    # Connects Flask-SQLAlchemy to this app and creates any missing
    # tables (see the big comment in database.py for exactly what
    # this does).
    init_db(app)

    # ------------------------------------------------------------
    # TEMPORARY health-check route.
    # This lets us confirm RIGHT NOW that the app starts and the
    # database connection actually works, before we build any real
    # features. In the next module, this gets replaced by routes.py
    # (the Dashboard, the REST API endpoints, etc.) - this route is
    # just today's "it's alive!" checkpoint.
    # ------------------------------------------------------------
    @app.route("/health")
    def health_check():
        return jsonify({
            "status": "ok",
            "message": "Brand Management System backend is running and connected to MySQL.",
        })

    return app


# This `if` block only runs when you execute this file DIRECTLY
# (`python app.py`) - NOT when this file is imported by another
# file (e.g. by a test file, or by a WSGI server in production).
# This is a standard Python convention, not Flask-specific.
if __name__ == "__main__":
    app = create_app()
    # debug=True gives us auto-reload on code changes and detailed
    # error pages while developing. This MUST be turned off
    # (debug=False) before this ever goes to a real server, because
    # it can leak sensitive information in error pages.
    app.run(debug=True)
