"""Worker process for fluxqueue."""


class Worker:
    def __init__(self, scheduler):
        self.scheduler = scheduler

    def run_once(self):
        self.scheduler.dispatch()

    def submit(self, payload):
        if payload is None:
            payload = b"{}"
        return payload
