# When the second Save loses the first edit

Two windows open ticket 7 with the note “Inspect”. One technician saves “Replace belt”. A second technician, still looking at the old note, types “Call owner” and clicks Save. Both writes succeed in sequence. What should the second window show?

Run `python3 check.py` with assertions enabled. Two SQLite connections use temporary files and synthetic data. No dependencies beyond the standard library.

```
id only | changed 1 | ('Call owner', 2)
guarded | changed 0 | ('Replace belt', 1)
reviewed edit saved at rev 2 | deleted row detected
```

Bind the revision **from when the form opened** in the same statement that changes the note.

```sql
UPDATE ticket SET note = ?, rev = rev + 1 WHERE id = ? AND rev = ?
```

If the statement succeeds but affects zero rows, keep the draft visible. Fetch the current row. If it exists, show both notes for review and use the displayed revision on the next save. If it has disappeared, offer to copy the draft. A database error needs its own handling.

Every writer must advance the revision. Use stable IDs that cannot be recycled for another ticket. This fixture schedules two saves in sequence and tests stale data, not lock contention. It exercises SQLite through Python only.

[SQLite UPDATE](https://sqlite.org/lang_update.html) · [Changed rows](https://sqlite.org/c3ref/changes.html)

Created with Codex assistance and tested locally.
