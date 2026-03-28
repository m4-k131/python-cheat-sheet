import csv
import io
import os
from pathlib import Path


# --- pathlib ---
p = Path("subdir/file.txt")
parent: Path = p.parent
stem: str = p.stem
_ = list(Path(".").glob("*.py"))


# --- os.walk ---
for dirpath, dirnames, filenames in os.walk("."):
    _ = (dirpath, dirnames[:1], filenames[:1])
    break


# --- shutil (copy when you need it) ---
# shutil.copy2(src, dst)
# shutil.copytree(src_dir, dst_dir, dirs_exist_ok=True)


# --- CSV DictWriter ---
rows = [{"a": 1, "b": "x"}, {"a": 2, "b": "y"}]
fieldnames = list(rows[0].keys())
buf = io.StringIO()
w = csv.DictWriter(buf, fieldnames=fieldnames, quoting=csv.QUOTE_NONNUMERIC)
w.writeheader()
for row in rows:
    w.writerow(row)
csv_text = buf.getvalue()


# --- CSV row writer ---
buf2 = io.StringIO()
writer = csv.writer(buf2, quoting=csv.QUOTE_NONNUMERIC)
writer.writerow(["col1", "col2"])
for row in [[1, "a"], [2, "b"]]:
    writer.writerow(row)
csv_text2 = buf2.getvalue()
