"""Dispatch loop for fluxqueue."""


class Scheduler:
    def __init__(self, queue, workers=1):
        self.queue = queue
        self.workers = workers
        self.cursor = 0
        self.dispatched = set()

    def dispatch(self):
        while not self.queue.empty():
            job = self.queue.get()
            job_id = job.get("id") if isinstance(job, dict) else None
            if job_id in self.dispatched:
                continue
            self.dispatched.add(job_id)
            worker = self.cursor % self.workers
            self.cursor += 1
            self.handle(job, worker)

    def handle(self, job, worker):
        raise NotImplementedError
