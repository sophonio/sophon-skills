"""Queries over the entries table."""

from datetime import timedelta


def add_entry(connection, owner, start, minutes):
    with connection.cursor() as cursor:
        cursor.execute(
            "INSERT INTO entries (owner, start_at, minutes) VALUES (%s, %s, %s)",
            (owner, start, minutes),
        )
    connection.commit()


def week_minutes(connection, owner, monday):
    with connection.cursor() as cursor:
        cursor.execute(
            "SELECT COALESCE(SUM(minutes), 0) FROM entries"
            " WHERE owner = %s AND start_at >= %s AND start_at < %s",
            (owner, monday, monday + timedelta(days=7)),
        )
        return cursor.fetchone()[0]
