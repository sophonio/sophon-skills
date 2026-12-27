# hours

Keeps time entries in PostgreSQL and sums the minutes of a week per owner.

## Commands

- Test: `python -m unittest discover -s tests` (a recording connection, no database needed)

## Rules

- Python 3.10 or later, standard library only. Callers pass in an open database connection.
- The files in `migrations/` run in order against PostgreSQL 16, before the new version is deployed.
- A deploy is rolling: for about ten minutes the old and the new version use the same database.
- In production `entries` holds about 40 million rows and takes writes all day.
