"""Offline tests for the generated database skills (postgres, mysql, mssql, oracle).

They pin which account a call connects with. Sophon v3 keeps one connection per service and person and
puts every stored field, under its manifest key, into `params` for every tool of the skill
(src/Sophon.Skills/SandboxedTool.cs); no named connection and no role is chosen for the skill. So the
skill itself must pick the read or the write account, and must never replace one with the other.

The drivers and sqlglot are fakes: no database, no network, nothing to install.
"""
import contextlib
import enum
import importlib.util
import io
import json
import sys
import types

from mockhttp import REPO, check

ENGINES = {
    # engine: (default port, database field, TLS-on check of the driver's connect arguments)
    "postgres": (5432, "database", lambda kw: kw["ssl_context"].check_hostname is True),
    "mysql": (3306, "database", lambda kw: kw["ssl"].check_hostname is True and not kw["ssl_disabled"]),
    "mssql": (1433, "database", lambda kw: bool(kw["cafile"]) and kw["validate_host"] is True),
    "oracle": (1521, "serviceName", lambda kw: kw["protocol"] == "tcps" and kw["ssl_server_dn_match"] is True),
}
TLS_OFF = {
    "postgres": lambda kw: kw["ssl_context"] is False,
    "mysql": lambda kw: kw["ssl"] is None and kw["ssl_disabled"] is True,
    "mssql": lambda kw: kw["cafile"] is None,
    "oracle": lambda kw: kw["protocol"] == "tcp",
}
READ = {"readUsername": "reader-account", "readPassword": "reader-secret-value"}
WRITE = {"writeUsername": "writer-account", "writePassword": "writer-secret-value-longer"}

ok = True


# --- fakes ------------------------------------------------------------------------------------------

class FakeCursor:
    def __init__(self, connection):
        self.connection, self.description, self.rowcount = connection, None, -1

    def execute(self, sql, values=()):
        self.connection.driver.sql.append(sql)
        if self.connection.driver.fail_with:
            raise RuntimeError(self.connection.driver.fail_with)
        if sql.lstrip().upper().startswith("SELECT"):
            self.description = [("value",)]
        else:
            self.description, self.rowcount = None, 3

    def fetchmany(self, size):
        return [(1,)]

    def close(self):
        pass


class FakeConnection:
    def __init__(self, driver):
        self.driver = driver

    def cursor(self):
        return FakeCursor(self)

    def commit(self):
        self.driver.ended.append("commit")

    def rollback(self):
        self.driver.ended.append("rollback")

    def close(self):
        self.driver.ended.append("close")


class FakeDriver:
    """Records every connect() of whichever driver the skill imports."""

    def __init__(self, fail_with=None, refuse_with=None):
        self.connects, self.sql, self.ended = [], [], []
        self.fail_with, self.refuse_with = fail_with, refuse_with

    def connect(self, **kwargs):
        self.connects.append(kwargs)
        if self.refuse_with:
            raise RuntimeError(self.refuse_with)
        return FakeConnection(self)


class Node:
    def walk(self):
        return [self]


def fake_modules(driver):
    exp = types.ModuleType("sqlglot.exp")
    for name in ("Select", "Union", "Except", "Intersect", "Update"):
        setattr(exp, name, type(name, (Node,), {}))
    sqlglot = types.ModuleType("sqlglot")
    sqlglot.exp = exp
    sqlglot.ErrorLevel = enum.Enum("ErrorLevel", {"RAISE": "RAISE"})

    def parse(sql, read, error_level):
        # As the real one: text left over after a statement is an error, and it is dropped in silence
        # unless error_level is the enum member. The string "RAISE" is not equal to it.
        if " DROP " in sql and error_level is sqlglot.ErrorLevel.RAISE:
            raise RuntimeError("Invalid expression / Unexpected token")
        return [exp.Select() if part.strip().upper().startswith("SELECT") else exp.Update()
                for part in sql.split(";") if part.strip()]

    sqlglot.parse = parse
    modules = {"sqlglot": sqlglot, "sqlglot.exp": exp}
    for name in ("pg8000", "pg8000.dbapi", "pymysql", "pytds", "oracledb"):
        modules[name] = types.ModuleType(name)
        modules[name].connect = driver.connect
    modules["pg8000"].dbapi = modules["pg8000.dbapi"]
    modules["certifi"] = types.ModuleType("certifi")
    modules["certifi"].where = lambda: "/fake/cacert.pem"
    return modules


def manifest(engine):
    with open(f"{REPO}/skills/{engine}/manifest.json", encoding="utf-8") as handle:
        return json.load(handle)


def stored(engine, *accounts, **extra):
    """The connection as the vault holds it: every value is a string."""
    fields = {"host": "db.example.test", "port": "", ENGINES[engine][1]: "shop", "tlsMode": "verify"}
    for account in accounts:
        fields.update(account)
    fields.update(extra)
    return fields


def call(engine, tool, connection, arguments=None, driver=None):
    """Run one tool as SandboxedTool.cs does: the arguments, the tool name, then the stored fields, where
    a stored field gives way to an argument of the same name unless it is a secret."""
    driver = driver or FakeDriver()
    params = dict(arguments or {})
    params["tool"] = f"{engine}.{tool}"
    secrets = {f["key"] for f in manifest(engine)["integration"]["fields"] if f["type"] == "secret"}
    for key, value in connection.items():
        if key not in params or key in secrets:
            params[key] = value
    fakes = fake_modules(driver)
    before = {name: sys.modules.get(name) for name in fakes}
    sys.modules.update(fakes)
    out = io.StringIO()
    try:
        with open(f"{REPO}/skills/{engine}/main.py", encoding="utf-8") as handle:
            code = compile(handle.read(), f"{engine}/main.py", "exec")
        with contextlib.redirect_stdout(out):
            exec(code, {"params": params})
    finally:
        for name, module in before.items():
            if module is None:
                sys.modules.pop(name, None)
            else:
                sys.modules[name] = module
    return json.loads(out.getvalue()), driver


def account(driver):
    return [(kw["user"], kw["password"]) for kw in driver.connects]


READER = (READ["readUsername"], READ["readPassword"])
WRITER = (WRITE["writeUsername"], WRITE["writePassword"])
SELECT = {"sql": "SELECT 1"}
UPDATE = {"sql": "UPDATE t SET a = 1"}

for engine, (port, database_field, tls_on) in ENGINES.items():
    print(f"scenario: {engine}")
    doc = manifest(engine)
    both = stored(engine, READ, WRITE)
    read_calls = {"ping": {}, "list_tables": {}, "describe_table": {"table": "orders"}, "query": SELECT}
    if engine != "mysql":
        read_calls["list_schemas"] = {}

    names = {t["name"].split(".", 1)[1] for t in doc["tools"]}
    ok &= check("every tool is covered here", names == set(read_calls) | {"execute"}, str(names))

    # The read tools use the read account, also when a write account is stored.
    for tool, arguments in read_calls.items():
        out, driver = call(engine, tool, both, arguments)
        ok &= check(f"{tool} succeeds without a connectionId", "error" not in out, str(out))
        ok &= check(f"{tool} connects with the read account only",
                    bool(driver.connects) and set(account(driver)) == {READER}, str(driver.connects))
    out, _ = call(engine, "ping", both)
    ok &= check("ping reports ok", out == {"ok": True}, str(out))

    # The execute tool uses the write account, and only that.
    out, driver = call(engine, "execute", both, UPDATE)
    ok &= check("execute connects once, with the write account", account(driver) == [WRITER], str(driver.connects))
    ok &= check("execute commits and reports the rows", out.get("rowsAffected") == 3 and "commit" in driver.ended,
                f"{out} {driver.ended}")
    out, driver = call(engine, "query", both, SELECT)
    ok &= check("query never commits", "commit" not in driver.ended and "rollback" in driver.ended, str(driver.ended))

    # No fallback in either direction: refused before a connection is opened.
    partial = [("absent", {}), ("blank", {"writeUsername": "", "writePassword": " "}),
               ("without a password", {"writeUsername": "writer-account"}),
               ("without a username", {"writePassword": "writer-secret-value-longer"})]
    for label, write_part in partial:
        out, driver = call(engine, "execute", stored(engine, READ, write_part), UPDATE)
        ok &= check(f"execute is refused when the write account is {label}",
                    driver.connects == [] and "write username" in out.get("error", "")
                    and "write password" in out.get("error", ""), f"{out} {driver.connects}")
    for tool, arguments in read_calls.items():
        out, driver = call(engine, tool, stored(engine, WRITE), arguments)
        ok &= check(f"{tool} never falls back to the write account",
                    driver.connects == [] and "read username" in out.get("error", ""), f"{out} {driver.connects}")

    # A write cannot pass through the read tool.
    out, driver = call(engine, "query", both, UPDATE)
    ok &= check("query refuses a statement that is not a SELECT", driver.connects == [] and "error" in out, str(out))

    # SQL Server runs both statements of this batch: no semicolon separates them.
    for tool in ("query", "execute"):
        out, driver = call(engine, tool, both, {"sql": "SELECT a FROM t WHERE a = 1 DROP TABLE t COMMIT"})
        ok &= check(f"{tool} refuses a second statement without a semicolon",
                    driver.connects == [] and "single statement" in out.get("error", ""), str(out))

    # The rest of the connection.
    _, driver = call(engine, "ping", both)
    kw = driver.connects[0]
    ok &= check("host, default port and database arrive",
                (kw.get("host") or kw.get("server")) == "db.example.test" and kw["port"] == port
                and (kw.get("database") or kw.get("service_name")) == "shop", str(kw))
    ok &= check("TLS is verified", tls_on(kw), str(kw))
    _, driver = call(engine, "ping", stored(engine, READ, port="6000", tlsMode="disable"))
    ok &= check("a stored port and disabled TLS are used",
                driver.connects[0]["port"] == 6000 and TLS_OFF[engine](driver.connects[0]), str(driver.connects))
    _, driver = call(engine, "ping", stored(engine, READ, tlsMode=""))
    ok &= check("a missing TLS choice means verified", tls_on(driver.connects[0]), str(driver.connects))

    # Driver errors carry no secret of either account.
    leak = " ".join([*READER, *WRITER, "db.example.test"])
    for tool, arguments in (("query", SELECT), ("execute", UPDATE)):
        for failing in (FakeDriver(fail_with=leak), FakeDriver(refuse_with=leak)):
            out, _ = call(engine, tool, both, arguments, failing)
            left = [s for s in (*READER, *WRITER, "db.example.test", "longer") if s in out.get("error", s)]
            ok &= check(f"{tool} error text is redacted", not left, f"{left} in {out}")

    # The skill trims the username and the host before use, so the driver reports the trimmed text.
    padded = stored(engine, {**READ, "readUsername": " reader-account "}, host=" db.example.test ")
    out, _ = call(engine, "query", padded, SELECT, FakeDriver(refuse_with="reader-account at db.example.test"))
    ok &= check("a trimmed username and host are redacted too",
                "reader-account" not in out["error"] and "db.example.test" not in out["error"], str(out))

    # The manifest: usable by a model on v3, and closed to arguments that would replace connection fields.
    keys = [f["key"] for f in doc["integration"]["fields"]]
    ok &= check("stored field keys are unchanged",
                keys == ["host", "port", database_field, "tlsMode", "readUsername", "readPassword",
                         "writeUsername", "writePassword"], str(keys))
    ok &= check("the write account is optional, the read account is not",
                {f["key"]: f["required"] for f in doc["integration"]["fields"] if "sername" in f["key"]
                 or "assword" in f["key"]} == {"readUsername": True, "readPassword": True,
                                               "writeUsername": False, "writePassword": False})
    for tool in doc["tools"]:
        schema = tool["parameters"]
        ok &= check(f"{tool['name']} declares no connectionId and no connection field",
                    not ({"connectionId", *keys} & set(schema["properties"])) and
                    "connectionId" not in schema["required"], str(schema))
        ok &= check(f"{tool['name']} refuses undeclared arguments (host, tlsMode)",
                    schema.get("additionalProperties") is False, str(schema))
    for name in ("manifest.json", "main.py", "README.md"):
        with open(f"{REPO}/skills/{engine}/{name}", encoding="utf-8") as handle:
            text = handle.read()
        ok &= check(f"{name} names no tool or runtime that Sophon lacks",
                    not any(s in text for s in ("list_connections", "connectionId", "SOPHON_DATABASE_PATH")))

print("scenario: Oracle before 23ai needs FROM DUAL")
_, driver = call("oracle", "ping", stored("oracle", READ))
ok &= check("oracle.ping selects from DUAL", driver.sql == ["SELECT 1 FROM DUAL"], str(driver.sql))

print("scenario: the skill folders match the generator")
spec = importlib.util.spec_from_file_location("generate_database_skills", f"{REPO}/build/generate_database_skills.py")
generator = importlib.util.module_from_spec(spec)
sys.dont_write_bytecode = True
spec.loader.exec_module(generator)
ok &= check("the generator knows exactly these engines", set(generator.ENGINES) == set(ENGINES), str(set(generator.ENGINES)))
for engine in ENGINES:
    for name, text in getattr(generator, "render", lambda e: {"render()": ""})(engine).items():
        try:
            with open(f"{REPO}/skills/{engine}/{name}", encoding="utf-8", newline="") as handle:
                same = handle.read() == text
        except OSError:
            same = False
        ok &= check(f"skills/{engine}/{name} is what the generator writes", same)

print("\nALL PASS" if ok else "\nFAILURES")
sys.exit(0 if ok else 1)
