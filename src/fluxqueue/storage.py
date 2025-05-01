"""Persistence helpers for fluxqueue."""


class Storage:
    def __init__(self, path):
        self.path = path

    def checkpoint(self, payload):
        with open(self.path, "wb") as fh:
            fh.write(payload)
