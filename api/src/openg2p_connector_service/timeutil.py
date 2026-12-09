from datetime import datetime, timezone


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def naive_utc_now() -> datetime:
    """Now in UTC, with tzinfo stripped.

    Every DateTime column in this service is TIMESTAMP WITHOUT TIME ZONE, and
    asyncpg refuses a tz-aware value for one:

        invalid input for query argument $1: datetime.datetime(...)
        (can't subtract offset-naive and offset-aware datetimes)

    Readers normalise a naive value back to UTC with as_utc() / _should_poll(),
    so storing naive UTC is what the rest of the code already assumes. Use
    utc_now() for anything that stays in Python (arithmetic, API responses) and
    this for anything written to a column.
    """
    return datetime.now(timezone.utc).replace(tzinfo=None)


def as_utc(value: datetime | None) -> datetime | None:
    if value is None:
        return None
    if value.tzinfo is None:
        return value.replace(tzinfo=timezone.utc)
    return value.astimezone(timezone.utc)


def utc_iso(value: datetime | None) -> str | None:
    if value is None:
        return None
    aware = as_utc(value)
    assert aware is not None
    return aware.isoformat().replace("+00:00", "Z")
