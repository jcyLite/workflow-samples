"""Three real pytest runs in a disposable workspace, with no CI credentials."""
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET
import subprocess
import sys


def run(root, report, selection):
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-c", "pytest.ini",
         "--junitxml", str(report), selection],
        cwd=root, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
    )
    if result.returncode:
        raise RuntimeError(result.stdout)


def count(report):
    return len(ET.parse(report).findall(".//testcase"))


def main():
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "pytest.ini").write_text("[pytest]\n")
        (root / "test_orders.py").write_text(
            "def test_total(): assert sum([2, 3]) == 5\n"
            "def test_lines(): assert len([2, 3]) == 2\n"
        )
        reports = root / "reports"
        reports.mkdir()
        run(root, reports / "full.xml", "test_orders.py")
        run(root, reports / "retry.xml", "test_orders.py::test_lines")
        total = sum(count(f) for f in reports.glob("*.xml"))
        retry = count(reports / "retry.xml")
        assert (total, retry) == (3, 1)
        print(f"Reused folder: glob found {total} cases, latest invocation ran {retry}.")
        with TemporaryDirectory(dir=root) as fresh:
            current = Path(fresh) / "retry.xml"
            run(root, current, "test_orders.py::test_lines")
            scoped = sum(count(f) for f in Path(fresh).glob("*.xml"))
            assert scoped == 1
            print(f"Fresh folder: glob found {scoped} case, latest invocation ran 1.")


if __name__ == "__main__":
    main()
