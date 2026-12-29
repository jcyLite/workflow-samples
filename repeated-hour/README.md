# Saving two different 01:30 snapshots

Run `python3 check.py` with Python 3.9+ and the system IANA time zone database.
No downloads, receiver or sample files are needed.

At 01:00 UTC on 25 October 2026 the UK clock goes back. The first two synthetic
snapshots both read 01:30 in London, an hour apart. The third arrives in the
same UTC second as the second snapshot. A filename based only on local clock
digits loses the distinction in both cases.

The test rejects an offset-free timestamp before creating a file. Otherwise
Python could silently assume the host’s local time zone. It then uses UTC inputs. It keeps local time and
its offset inside each record, then opens a UTC-named file in exclusive
creation mode. An existing path advances the suffix. The program reads back
all three records before removing the temporary directory.

This protects existing files from replacement. It cannot repair an incorrect
clock or a partial write after power loss. The 101st file in one second
raises an explicit error. No flight data is collected. Prepared with OpenAI
Codex assistance and tested locally on macOS.

[Python time zone examples](https://docs.python.org/3/library/zoneinfo.html)
