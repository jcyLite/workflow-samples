# Why did my CSV test pass after the amount changed?

A test writes an invoice for 1,234 cents. The export matches the reference. Then the test rewrites the same file with 1,324 cents and checks again. Python reports a match a second time, even with `shallow=False`. How can a 90-cent difference disappear?

## Run the experiment

Download [check.py](check.py) and run `python3 check.py`. It uses two synthetic files in a temporary directory and needs only the standard library. These were the results on CPython 3.9.6 and 3.12.13 on macOS.

```text
initial deep=True | rewritten shallow=True | repeated deep=True
bytes=False | after clear_cache deep=False
```

The example deliberately restores a fixed modification time after each write. This models an export job that preserves timestamps. It also makes the test independent of the speed of your machine.

## Separate two reasons for a match

First, the default shallow comparison can declare two regular files equal from their sizes and modification times. Replacing 1234 with 1324 changes no field width. The file size stays the same.

Second, a deep comparison can reuse an earlier result. The first deep check reads the files while they are identical. The next check sees the same paths and file signatures. In the versions tested, it returns the earlier result. Clearing the comparison cache before the deep check makes the difference visible.

Try moving the first deep comparison below the second write. Predict which result will change before you run it. The assertion about the initial match should now fail. Then change 1324 to 13240. The size check will catch the change before the experiment gets to the cache.

## Choose the assertion that matches the promise

For small, completed exports whose bytes must match exactly, compare the bytes directly. For an invoice contract that permits varying line endings or column order, parse the CSV and check the invoice ID and integer amount instead. A byte comparison would flag some perfectly valid exports.

Clearing the cache has process-wide effects. It also cannot make a file stable while another process is writing it. Arrange a completion signal or a stable snapshot first. The cache observation is version-specific. The script asserts the real difference and the fresh comparison so it can also run on a version that changes cache behavior.

[Python filecmp reference](https://docs.python.org/3/library/filecmp.html)

Created with OpenAI Codex assistance.
