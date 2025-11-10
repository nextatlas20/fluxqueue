"""Experimental terminal dashboard for fluxqueue."""


def render(queue):
    return "queue depth: %d" % len(queue)
