"""Adaptive rate limiting for fluxqueue."""

import time


class RateLimiter:
    def __init__(self, rate=100, window=1.0):
        self.rate = rate
        self.window = window
        self.tokens = rate
        self.refilled_at = time.monotonic()

    def _refill(self):
        now = time.monotonic()
        if now - self.refilled_at >= self.window:
            self.tokens = self.rate
            self.refilled_at = now

    def allow(self):
        self._refill()
        if self.tokens <= 0:
            return False
        self.tokens -= 1
        return True
