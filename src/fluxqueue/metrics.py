"""Runtime metrics for fluxqueue."""


class Gauges:
    def __init__(self):
        self.values = {}

    def set(self, name, value):
        self.values[name] = value

    def queue_depth(self, queue):
        return len(queue)
