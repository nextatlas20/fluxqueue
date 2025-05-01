"""Worker process for fluxqueue."""


class Worker:
    def __init__(self, scheduler):
        self.scheduler = scheduler

    def run_once(self):
        self.scheduler.dispatch()
