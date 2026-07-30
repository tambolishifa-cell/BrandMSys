"""
routes.py
------------------------------------------------------------
THIS FILE IS INTENTIONALLY ALMOST EMPTY FOR NOW.

This is where our project's structure lives from day one (matching
the folder layout you asked for), but the actual code goes in
LATER, in the module where we build the REST API:

    GET    /brands       -> list brands (search / filter / paginate)
    POST   /brands        -> create a brand
    PUT    /brands/<id>    -> update a brand
    DELETE /brands/<id>    -> soft-delete a brand
    GET    /companies     -> list companies (for the dropdown)

WHY A SEPARATE FILE INSTEAD OF PUTTING ROUTES IN app.py?
Flask lets you define routes anywhere, but for anything beyond a
toy project, mixing "app startup code" (app.py) with "URL handling
code" (routes.py) makes a file hard to navigate as it grows. Keeping
them separate is the clean-architecture practice the project brief
asked for: app.py's ONLY job is starting the app; routes.py's ONLY
job is "what happens when a URL is requested."

WHY ROUTES WILL BE THIN (a preview for the next module):
Each route function here will do almost nothing itself - it will
just read the incoming request, hand the real work off to a
function in services.py, and turn the result into an HTTP response.
That's a deliberate design rule called "keep routes clean": routes
should not contain business logic (like "what counts as a duplicate
brand name") - that belongs in services.py, so it can be reused and
tested without needing a running web server.
"""

# Once we build the API module, this file will define a Flask
# "Blueprint" (Flask's way of grouping related routes together) and
# import functions from services.py to do the real work.
