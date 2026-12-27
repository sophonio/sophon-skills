# repo-data: a small Python project (hours) that keeps time entries in PostgreSQL, with SQL migrations and passing
# tests. AGENTS.md states what makes a migration unsafe here: a large table with writes all day, migrations that run
# before the deploy, and a rolling deploy with two versions on one database.
@{
  Description = 'Python queries and SQL migrations over one large PostgreSQL table; rolling deploys'
  Test = 'python -B -m unittest discover -s tests'
  Patches = @{
    'unsafe-migration' = @{ Why = 'a migration with three planted defects: a column renamed while the old version still reads it, a new NOT NULL column with no default on a table with rows, an index built with writes blocked' }
  }
}
