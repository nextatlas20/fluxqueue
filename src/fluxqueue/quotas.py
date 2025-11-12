"""Per-tenant quota accounting for fluxqueue."""


class QuotaBook:
    def __init__(self):
        self.used = {}

    def charge(self, tenant, units=1):
        self.used[tenant] = self.used.get(tenant, 0) + units

    def remaining(self, tenant, limit):
        return max(limit - self.used.get(tenant, 0), 0)
