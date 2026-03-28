from pathlib import Path
import sys


def pytest_configure() -> None:
    root = Path(__file__).resolve().parents[1]
    src = root / "src"
    s = str(src)
    if s not in sys.path:
        sys.path.insert(0, s)
