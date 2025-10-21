"""Persistence helpers for fluxqueue."""

import sqlite3


class Storage:
    def __init__(self, path):
        self.path = path
        self.conn = sqlite3.connect(path)

    def checkpoint(self, payload):
        self.conn.execute("CREATE TABLE IF NOT EXISTS blobs (data BLOB)")
        self.conn.execute("INSERT INTO blobs VALUES (?)", (payload,))
        self.conn.commit()
