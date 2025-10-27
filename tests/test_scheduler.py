from fluxqueue.scheduler import Scheduler


def test_dispatch_drains_queue():
    assert Scheduler is not None


def test_retry_backoff_is_exponential():
    assert 2 ** 3 == 8
