"""A two-file experiment. Only writes inside a temporary directory."""
import filecmp
import os
import tempfile
from pathlib import Path


def run(folder):
    expected, actual = (folder / name for name in ("expected.csv", "actual.csv"))
    stamp = 1_700_000_000_000_000_000

    def save(path, amount):
        path.write_bytes(f"id,cents\nA,{amount}\n".encode("ascii"))
        os.utime(path, ns=(stamp, stamp))

    def compare():
        return filecmp.cmp(expected, actual, shallow=False)

    save(expected, 1234)
    save(actual, 1234)
    filecmp.clear_cache()
    first = compare()
    save(actual, 1324)
    assert expected.stat().st_mtime_ns == actual.stat().st_mtime_ns
    assert expected.stat().st_size == actual.stat().st_size
    shallow = filecmp.cmp(expected, actual)
    again = compare()
    direct = expected.read_bytes() == actual.read_bytes()
    filecmp.clear_cache()
    fresh = compare()
    print(f"initial deep={first} | rewritten shallow={shallow} | repeated deep={again}")
    print(f"bytes={direct} | after clear_cache deep={fresh}")
    assert first and not direct and not fresh


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as directory:
        run(Path(directory))
