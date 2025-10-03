# Retry semantics

Jobs are retried three times before they are dead-lettered.

A retry uses exponential backoff starting at 200 ms.
