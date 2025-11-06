"""Worker process for fluxqueue."""


class Worker:
    def __init__(self, scheduler):
        self.scheduler = scheduler
        self.acked = []
        self.closed = False

    def run_once(self):
        self.scheduler.dispatch()

    def acknowledge(self, jobs):
        self.acked.extend(jobs)
        return len(self.acked)

    def close(self):
        self.closed = True

    def submit(self, payload):
        if payload is None:
            payload = b"{}"
        return payload
