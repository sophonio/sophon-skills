# MySQL and MariaDB skill

Connect one MySQL and MariaDB database to Sophon, inspect its schema, and answer questions with SQL. The
agent reads table metadata, writes the query, and explains the returned rows. The skill itself does
not call a language model or sample rows automatically.

## Tools

| Tool | Risk | Account | What it does |
|------|------|---------|--------------|
| `mysql.ping` | none | read | Test the connection |
| `mysql.list_tables` | none | read | List tables and views |
| `mysql.describe_table` | none | read | Columns, types, keys and relationships of a table |
| `mysql.query` | low | read | Run one SELECT statement |
| `mysql.execute` | high | write | Run one statement of any kind and commit it |

`mysql.query` and `mysql.execute` return `elapsedMs` with either `columns`, `rows`, `rowCount` and
`truncated`, or `rowsAffected`. They return 100 rows by default and 1,000 at most; the list tools
return 100 entries by default and 500 at most.

Both SQL tools parse the statement before they connect. They refuse more than one statement, and SQL that
the bundled parser (`sqlglot`) cannot read, even where the server would accept it.

## Connection

In Sophon's Connections settings, connect MySQL and MariaDB with the host, port (default
3306), database, TLS choice, and the read account. Sophon keeps one connection per person
for this skill, so it works with one database at a time.

- **Read account** (required): use an account with read-only grants. Its queries run in a read-only
  transaction.
- **Write account** (optional): only `mysql.execute` uses it. Without a write username and a write
  password that tool refuses to run. No tool ever uses one account in place of the other.

The database server's own grants are the final authority for which statements can run. Sophon stores
the connection in its credential vault and hands all its fields to the sandboxed skill process on
each call; the skill uses only the account of the called tool and removes both accounts and the host
from error messages.

The skill runs in Sophon's sandbox. In its container `localhost` is the container itself, so give a
host name or address that the container can reach. Authentication is by username and password only.

`verify` checks the server certificate and its host name against the sandbox's certificate
authorities. A certificate from a private authority is refused. With TLS disabled, an account that
uses `caching_sha2_password` (the MySQL 8 default) can fail to sign in.

## Upgrading from 1.0.0

Version 1.0.0 required the id of a named connection, which Sophon has no way to supply. It is gone, and
arguments that a tool does not declare are now refused. The connection fields keep their names.

## Third-party software and trademarks

This skill uses the pinned Python dependencies in `manifest.json`. MySQL and MariaDB is a trademark
of its respective owner. This is an independent integration, not an official product of that owner.
