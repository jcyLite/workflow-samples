"""Python 3.9+ with IANA time zone data. No radio, network or aircraft data."""
from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory
from zoneinfo import ZoneInfo


def save(folder, instant, label):
    if instant.utcoffset() is None:
        raise ValueError("An explicit UTC offset is required")
    utc = instant.astimezone(timezone.utc)
    local = utc.astimezone(ZoneInfo("Europe/London"))
    stamp = utc.strftime("%Y%m%dT%H%M%SZ")
    for index in range(100):
        path = folder / f"{stamp}-{index:02}.txt"
        try:
            with path.open("x", encoding="utf8") as dest:
                dest.write(f"{local.isoformat()} {label}\n")
            return path
        except FileExistsError:
            continue
    raise FileExistsError("100 snapshots already exist for this second")


def run(folder):
    try:
        save(folder, datetime(2026, 10, 25, 1, 30), "ambiguous")
    except ValueError as err:
        assert str(err) == "An explicit UTC offset is required"
        assert not list(folder.iterdir())
    else:
        raise AssertionError("Accepted a timestamp without an offset")
    london = ZoneInfo("Europe/London")
    times = [datetime(2026, 10, 25, hour, 30, tzinfo=timezone.utc) for hour in (0, 1, 1)]
    local = [t.astimezone(london) for t in times]
    naive = [t.strftime("%Y%m%d-%H%M%S.txt") for t in local]
    assert len(set(naive)) == 1
    assert [t.fold for t in local] == [0, 1, 1]
    print("Local name collision:", naive[0])
    files = [save(folder, t, label) for t, label in zip(times, ("A", "B", "C"))]
    records = [p.read_text(encoding="utf8").strip() for p in sorted(folder.iterdir())]
    assert records == ["2026-10-25T01:30:00+01:00 A", "2026-10-25T01:30:00+00:00 B",
                       "2026-10-25T01:30:00+00:00 C"]
    for path, record in zip(files, records):
        print(path.name, record)


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        run(Path(tmp))
