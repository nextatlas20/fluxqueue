# fluxqueue

fluxqueue is a lightweight, dependency-free task queue for local development.

## Installation

    pip install fluxqueue

## Quick start

    fluxqueue put '{"task": "send-email"}'
    fluxqueue drain

Create a queue from Python:

    from fluxqueue import Queue

    q = Queue("jobs")
    q.put({"task": "send-email", "to": "dev@example.com"})
