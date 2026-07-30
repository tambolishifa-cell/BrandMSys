"""
models.py
------------------------------------------------------------
WHAT A "MODEL" IS:

A model is a Python class that represents ONE database table.
Each CLASS ATTRIBUTE (db.Column(...)) becomes one COLUMN in that
table. Each INSTANCE of the class (e.g. one Company object) becomes
one ROW in that table.

This is what "ORM" (Object-Relational Mapper) means: it lets you
work with normal Python objects (`company.company_name`) instead of
writing raw SQL strings (`SELECT company_name FROM company WHERE ...`).
SQLAlchemy translates between the two automatically.

THE TWO TABLES IN THIS FILE:
    Company (the spec calls it "Chain") - a business/company.
    Brand                                - belongs to exactly one Company.

RELATIONSHIP: One Company -> Many Brands.
This is called a "one-to-many" relationship, and it's built using
a FOREIGN KEY: the `chain_id` column on the Brand table, which
points back to a row in the Company table.
"""

from datetime import datetime
from database import db


class Company(db.Model):
    """
    Represents ONE ROW in the `company` table - i.e. one Chain/Company.

    Every Brand must belong to exactly one Company, so Company is
    the "parent" side of the relationship (a Company can have MANY
    Brands underneath it).
    """

    # __tablename__ tells SQLAlchemy the actual MySQL table name to
    # use. If you leave this out, SQLAlchemy guesses a name from the
    # class name - being explicit is clearer and avoids surprises.
    __tablename__ = "company"

    # ---- COLUMNS ----
    # db.Column(...) defines one column. The first argument is the
    # SQL data type; the keyword arguments are constraints.

    chain_id = db.Column(
        db.Integer,
        primary_key=True,          # Marks this as the table's primary key.
        autoincrement=True,        # MySQL auto-generates 1, 2, 3, ... for us.
    )

    company_name = db.Column(
        db.String(200),
        nullable=False,            # Required - a company must have a name.
    )

    gst_number = db.Column(
        db.String(15),
        nullable=False,
        unique=True,                # No two companies may share a GST number.
    )

    is_active = db.Column(
        db.Boolean,
        nullable=False,
        default=True,               # New companies start out Active.
    )

    created_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow,    # Stamped automatically when the row is INSERTed.
    )

    updated_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,   # Re-stamped automatically every time the row changes.
    )

    # ---- RELATIONSHIP ----
    # This does NOT create a database column. It's a Python-only
    # convenience: it lets us write `some_company.brands` in our
    # code to get a Python list of every Brand that belongs to this
    # Company, without writing a manual SQL JOIN ourselves.
    #
    #   backref="company"  -> also lets us go the OTHER direction:
    #                         `some_brand.company` gives back the
    #                         parent Company object.
    #   lazy=True           -> SQLAlchemy only runs the extra query
    #                         to fetch the brands WHEN you actually
    #                         access `.brands` (not automatically
    #                         every time you load a Company). This
    #                         keeps normal queries fast.
    #   cascade="all, delete-orphan" -> NOT used here on purpose:
    #                         we use SOFT delete (is_active=False),
    #                         never a real SQL DELETE, so we don't
    #                         want SQLAlchemy auto-deleting Brand
    #                         rows when a Company "disappears".
    brands = db.relationship("Brand", backref="company", lazy=True)

    def to_dict(self):
        """
        Converts this Company object into a plain Python dictionary.

        WHY WE NEED THIS: our REST API (built in a later module)
        sends data to the browser as JSON. Flask can only convert
        plain dicts/lists to JSON automatically - it does NOT know
        how to convert a custom class like `Company` by itself.
        This method is the "translator" between our database object
        and the JSON response.
        """
        return {
            "chain_id": self.chain_id,
            "company_name": self.company_name,
            "gst_number": self.gst_number,
            "is_active": self.is_active,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }

    def __repr__(self):
        # __repr__ controls what you see when you print() an object
        # or inspect it in a debugger - purely a developer convenience,
        # never shown to end users.
        return f"<Company {self.chain_id} - {self.company_name}>"


class Brand(db.Model):
    """
    Represents ONE ROW in the `brand` table.

    Every Brand belongs to exactly one Company, tracked via the
    `chain_id` foreign key column below.
    """

    __tablename__ = "brand"

    brand_id = db.Column(db.Integer, primary_key=True, autoincrement=True)

    brand_name = db.Column(db.String(200), nullable=False)

    # ---- FOREIGN KEY ----
    # `db.ForeignKey("company.chain_id")` tells MySQL: "the value in
    # this column MUST match an existing chain_id in the company
    # table (or be NULL, but we set nullable=False so it can't be)."
    # This is what actually enforces "every Brand belongs to exactly
    # one Company" at the DATABASE level, not just in our Python code.
    chain_id = db.Column(
        db.Integer,
        db.ForeignKey("company.chain_id"),
        nullable=False,
    )

    is_active = db.Column(db.Boolean, nullable=False, default=True)

    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    updated_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )

    def to_dict(self):
        """
        Same idea as Company.to_dict() - turns this row into a JSON-
        friendly dict. We ALSO include `company_name` here (even
        though it's not really a "Brand" column) because the
        Dashboard table needs to show the company's name next to
        each brand, and it's much simpler for the frontend if we
        hand it over ready-made instead of making it look the
        company up separately.
        """
        return {
            "brand_id": self.brand_id,
            "brand_name": self.brand_name,
            "chain_id": self.chain_id,
            # self.company works because of the `backref="company"`
            # we set up on the Company.brands relationship above -
            # SQLAlchemy automatically fetches the parent Company row.
            "company_name": self.company.company_name if self.company else None,
            "is_active": self.is_active,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }

    def __repr__(self):
        return f"<Brand {self.brand_id} - {self.brand_name}>"
