"""
services.py
------------------------------------------------------------
THIS FILE IS INTENTIONALLY ALMOST EMPTY FOR NOW - same reasoning
as routes.py's placeholder comment, so read that one first if you
haven't.

This is the "service layer" (also sometimes called the "business
logic layer"). It sits BETWEEN routes.py (which only knows about
HTTP requests/responses) and models.py (which only knows about
database tables). This is where rules like these will live:

    - "A brand name can't be duplicated within the same company."
    - "You can't soft-delete a brand that doesn't exist."
    - "Search should match brand_name OR company_name."

WHY BOTHER SEPARATING THIS FROM routes.py AT ALL?
Two big reasons, both standard industry practice:

  1. TESTABILITY: functions in here take normal Python values in
     and return normal Python values/objects out - no Flask
     `request` object involved. That means we can test
     "does adding a duplicate brand name get rejected?" directly,
     without needing to spin up a web server and send a fake HTTP
     request.

  2. REUSE: if we ever add a second way to create a brand (a CLI
     import script, a scheduled job, etc.), it can call the exact
     same service function that the API route calls - the
     duplicate-checking rule only has to be written once.
"""

# Once we build the API module, this file will define functions
# like get_all_brands(), create_brand(), update_brand(),
# soft_delete_brand(), and get_all_companies() - each one wrapping
# a db.session query plus whatever validation rules apply to it.
