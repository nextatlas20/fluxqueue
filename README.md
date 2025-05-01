# fluxqueue

fluxqueue is a lightweight, dependency-free task queue for local development.

## Installation

    pip install fluxqueue

## Quick start

    from fluxqueue import Queue

    q = Queue("jobs")
    q.put({"task": "send-email", "to": "dev@example.com"})
