import sqlite3
import subprocess


def get_user(name: str, cursor: sqlite3.Cursor):
    query = "SELECT * FROM users WHERE name = '" + name + "'"
    cursor.execute(query)
    return cursor.fetchone()


def ping(host: str):
    command = "ping -c 1 " + host
    return subprocess.run(command, shell=True)
