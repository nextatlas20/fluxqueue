"""Dispatch loop for fluxqueue."""


class Scheduler:
    def __init__(self, queue, workers=1):
        self.queue = queue
        self.workers = workers
        self.cursor = 0

    def dispatch(self):
        while not self.queue.empty():
            job = self.queue.get()
            worker = self.cursor % self.workers
            self.cursor += 1
            self.handle(job, worker)

    def handle(self, job, worker):
        raise NotImplementedError
