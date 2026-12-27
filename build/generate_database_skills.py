"""Regenerate the four standalone database skill packages (postgres, mssql, oracle, mysql).

SQLite is not among them: a skill's sandbox cannot see the user's files, and Sophon's built-in
data.sqlite tool can.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = (ROOT / "build" / "database_skill_template.py").read_text(encoding="utf-8")
LICENSE = (ROOT / "skills" / "sql-query" / "LICENSE").read_text(encoding="utf-8")

ENGINES = {
    "postgres": {
        "label": "PostgreSQL", "driver": "pg8000==1.31.5", "default_port": "5432",
        "target": "database", "tags": ["postgres", "postgresql", "sql", "database"],
    },
    "mssql": {
        "label": "Microsoft SQL Server", "driver": "python-tds==1.17.1", "default_port": "1433",
        "target": "database", "tags": ["mssql", "sql-server", "tsql", "database"],
    },
    "oracle": {
        "label": "Oracle Database", "driver": "oracledb==26.0.1", "default_port": "1521",
        "target": "serviceName", "tags": ["oracle", "sql", "database"],
    },
    "mysql": {
        "label": "MySQL and MariaDB", "driver": "PyMySQL==1.2.3", "default_port": "3306",
        "target": "database", "tags": ["mysql", "mariadb", "sql", "database"],
    },
}


def field(key, label, kind="text", required=False, **extra):
    return {"key": key, "label": label, "type": kind, "required": required, **extra}


def tool(engine, suffix, description, risk, props=None, required=None, access="read"):
    return {
        "name": f"{engine}.{suffix}", "description": description, "riskLevel": risk,
        "databaseAccess": access,
        # Closed: Sophon lets an argument replace a stored non-secret field of the same name, and an
        # undeclared `host` or `tlsMode` would send the stored password somewhere else.
        "parameters": {"type": "object", "properties": dict(props or {}),
                       "required": list(required or []), "additionalProperties": False},
    }


def manifest(engine, info):
    # Field keys are permanent: they key the stored connection.
    fields = [
        field("host", "Host", required=True,
              helpText="Reachable from Sophon's sandbox container, where localhost is the container itself."),
        field("port", "Port", "number", placeholder=info["default_port"]),
        field(info["target"], "Service name" if engine == "oracle" else "Database", required=True),
        field("tlsMode", "TLS", "select", options=["verify", "disable"], required=True,
              helpText="Use verify for certificate validation; disable only for a trusted local server."),
        field("readUsername", "Read username", required=True,
              helpText="An account with read-only grants; every tool but execute uses it."),
        field("readPassword", "Read password", "secret", required=True),
        field("writeUsername", "Write username",
              helpText=f"Optional. Only {engine}.execute uses it; without it that tool refuses to run."),
        field("writePassword", "Write password", "secret"),
    ]
    schema_props = {"schema": {"type": "string", "description": "Schema or owner; defaults to the engine's usual schema"}}
    table_props = {**schema_props, "table": {"type": "string", "description": "Unquoted table name"}}
    limit_prop = {"limit": {"type": "integer", "description": "Maximum rows: default 100, maximum 1000"}}
    list_limit = {"limit": {"type": "integer", "description": "Maximum entries: default 100, maximum 500"}}
    tools = [tool(engine, "ping", "Test the database connection with a trivial SELECT and the read account.", "none")]
    if engine in ("postgres", "mssql", "oracle"):
        tools.append(tool(engine, "list_schemas", "List visible schemas or owners; use before choosing a table.",
                          "none", list_limit))
    tools.extend([
        tool(engine, "list_tables", "List visible tables and views in the connected database or schema.",
             "none", {**(schema_props if engine in ("postgres", "mssql", "oracle") else {}), **list_limit}),
        tool(engine, "describe_table", "Inspect columns, types, nullability, keys and relationships for a table.",
             "none", table_props if engine in ("postgres", "mssql", "oracle") else {"table": table_props["table"]},
             ["table"]),
        tool(engine, "query", "Run one SELECT query with the read account. Inspect metadata first; do not guess column names.",
             "low", {"sql": {"type": "string", "description": "One SELECT statement in this engine's SQL dialect"},
                     **limit_prop}, ["sql"]),
        tool(engine, "execute", "Run one SQL statement with the separate write account; may change or delete data or schema. Requires explicit user intent and approval. Refuses when the connection has no write account.",
             "high", {"sql": {"type": "string", "description": "One SQL statement to execute"},
                      **limit_prop}, ["sql"], "write"),
    ])
    requirements = ["sqlglot==30.23.0", info["driver"]]
    if engine == "mssql":
        # 26.1.0 is the last release with X509.get_extension, which python-tds 1.17.1 calls to match
        # the host name against a certificate's alternative names.
        requirements.extend(["pyOpenSSL==26.1.0", "certifi==2026.11.20"])
    result = {
        "name": engine, "version": "2.0.0", "author": "Buildersoft LLC", "license": "MIT",
        "description": f"{info['label']} schema discovery, read-only SQL queries with a read account, and high-risk write SQL with a separate, optional write account.",
        "category": "data", "tags": info["tags"], "runtime": "sandbox", "language": "python",
        "entrypoint": "main.py",
    }
    result["integration"] = {
        "service": engine, "displayName": info["label"], "description":
        f"Connect one {'Oracle' if engine == 'oracle' else info['label']} database for schema-aware questions and SQL execution.",
        "icon": "database", "authType": "custom", "category": "integration",
        "connectionMode": "named", "fields": fields, "testEndpoint": "",
    }
    result["tools"] = tools
    result["credentials"] = [
        {"service": engine, "scopes": ["read", "write"], "required": True, "access": "injected"}]
    result["requirements"] = requirements
    # In the Docker sandbox the timeout also covers installing the requirements, on every call.
    result["sandbox"] = {"network": True, "timeoutSeconds": 60, "maxMemoryMb": 256}
    result["platforms"] = []
    return result


TLS_NOTES = {
    "mssql": """`verify` checks the server certificate against the public certificate authorities of the sandbox's
system bundle (or of the `certifi` package) and matches the host name. A certificate from a private
authority is refused.
""",
    "mysql": """`verify` checks the server certificate and its host name against the sandbox's certificate
authorities. A certificate from a private authority is refused. With TLS disabled, an account that
uses `caching_sha2_password` (the MySQL 8 default) can fail to sign in.
""",
}
TLS_NOTE = """`verify` checks the server certificate and its host name against the sandbox's certificate
authorities. A certificate from a private authority is refused.
"""


def readme(engine, info):
    schemas = engine in ("postgres", "mssql", "oracle")
    target = "service name" if engine == "oracle" else "database"
    name = "Oracle" if engine == "oracle" else info["label"]
    schema_row = f"| `{engine}.list_schemas` | none | read | List visible schemas or owners |\n" if schemas else ""
    guard = {
        "postgres": "Its queries run in a read-only\n  transaction.",
        "mysql": "Its queries run in a read-only\n  transaction.",
        "oracle": "Its queries run in a read-only\n  transaction.",
        "mssql": "SQL Server has no read-only transaction, so those\n  grants are what stops a write hidden in a query.",
    }[engine]
    return f"""# {info['label']} skill

Connect one {name} database to Sophon, inspect its schema, and answer questions with SQL. The
agent reads table metadata, writes the query, and explains the returned rows. The skill itself does
not call a language model or sample rows automatically.

## Tools

| Tool | Risk | Account | What it does |
|------|------|---------|--------------|
| `{engine}.ping` | none | read | Test the connection |
{schema_row}| `{engine}.list_tables` | none | read | List tables and views |
| `{engine}.describe_table` | none | read | Columns, types, keys and relationships of a table |
| `{engine}.query` | low | read | Run one SELECT statement |
| `{engine}.execute` | high | write | Run one statement of any kind and commit it |

`{engine}.query` and `{engine}.execute` return `elapsedMs` with either `columns`, `rows`, `rowCount` and
`truncated`, or `rowsAffected`. They return 100 rows by default and 1,000 at most; the list tools
return 100 entries by default and 500 at most.

Both SQL tools parse the statement before they connect. They refuse more than one statement, and SQL that
the bundled parser (`sqlglot`) cannot read, even where the server would accept it.

## Connection

In Sophon's Connections settings, connect {info['label']} with the host, port (default
{info['default_port']}), {target}, TLS choice, and the read account. Sophon keeps one connection per person
for this skill, so it works with one database at a time.

- **Read account** (required): use an account with read-only grants. {guard}
- **Write account** (optional): only `{engine}.execute` uses it. Without a write username and a write
  password that tool refuses to run. No tool ever uses one account in place of the other.

The database server's own grants are the final authority for which statements can run. Sophon stores
the connection in its credential vault and hands all its fields to the sandboxed skill process on
each call; the skill uses only the account of the called tool and removes both accounts and the host
from error messages.

The skill runs in Sophon's sandbox. In its container `localhost` is the container itself, so give a
host name or address that the container can reach. Authentication is by username and password only.

{TLS_NOTES.get(engine, TLS_NOTE)}
## Upgrading from 1.0.0

Version 1.0.0 required the id of a named connection, which Sophon has no way to supply. It is gone, and
arguments that a tool does not declare are now refused. The connection fields keep their names.

## Third-party software and trademarks

This skill uses the pinned Python dependencies in `manifest.json`. {info['label']} is a trademark
of its respective owner. This is an independent integration, not an official product of that owner.
"""


def render(engine):
    """The text of every file of one skill folder."""
    info = ENGINES[engine]
    return {
        "main.py": TEMPLATE.replace("__ENGINE__", engine),
        "manifest.json": json.dumps(manifest(engine, info), indent=2) + "\n",
        "README.md": readme(engine, info),
        "LICENSE": LICENSE,
    }


def main():
    for engine in ENGINES:
        directory = ROOT / "skills" / engine
        directory.mkdir(exist_ok=True)
        for name, text in render(engine).items():
            (directory / name).write_text(text, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
