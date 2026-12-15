from sqlalchemy.exc import OperationalError

from task_manager import database


def test_get_user_by_id_retries_one_invalidated_connection(monkeypatch):
    calls = 0
    expected_user = object()

    def get_user_once(_user_id):
        nonlocal calls
        calls += 1
        if calls == 1:
            error = OperationalError("SELECT", {}, Exception("connection closed"))
            error.connection_invalidated = True
            raise error
        return expected_user

    monkeypatch.setattr(database, "_get_user_by_id_once", get_user_once)

    assert database.get_user_by_id(1) is expected_user
    assert calls == 2


def test_get_user_by_id_does_not_retry_non_disconnect(monkeypatch):
    calls = 0

    def get_user_once(_user_id):
        nonlocal calls
        calls += 1
        raise OperationalError("SELECT", {}, Exception("database unavailable"))

    monkeypatch.setattr(database, "_get_user_by_id_once", get_user_once)

    try:
        database.get_user_by_id(1)
    except OperationalError:
        pass
    else:
        raise AssertionError("Expected OperationalError")

    assert calls == 1
