import os
from dataclasses import fields
from pathlib import Path

import psycopg
from psycopg import sql

SCHEMA = Path(__file__).with_name("schema.sql")


def connect():
    url = os.getenv("DATABASE_URL")
    if not url:
        raise RuntimeError("DATABASE_URL is not set. Start the project with ./start.sh")
    return psycopg.connect(url)


def copy_rows(connection, table, rows):
    if not rows:
        return
    columns = [field.name for field in fields(rows[0])]
    statement = sql.SQL("COPY {} ({}) FROM STDIN").format(
        sql.Identifier(table),
        sql.SQL(", ").join(map(sql.Identifier, columns)),
    )
    with connection.cursor() as cursor, cursor.copy(statement) as copy:
        for row in rows:
            copy.write_row([getattr(row, column) for column in columns])


def save(tables):
    with connect() as connection:
        connection.execute(SCHEMA.read_text())
        for table, rows in tables.items():
            copy_rows(connection, table, rows)
