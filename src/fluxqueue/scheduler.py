"""Dispatch loop for fluxqueue."""


class Scheduler:
    def __init__(self, queue):
        self.queue = queue

    def dispatch(self):
        while not self.queue.empty():
            job = self.queue.get()
            self.handle(job)

    def handle(self, job):
        raise NotImplementedError
