"""Adaptive rate limiting for fluxqueue."""


class RateLimiter:
    def __init__(self, rate=100):
        self.rate = rate
        self.tokens = rate

    def allow(self):
        if self.tokens <= 0:
            return False
        self.tokens -= 1
        return True
