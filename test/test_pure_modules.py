import hashlib
from pathlib import Path

import pytest

import classes_and_abc as cab
import datetime_and_time as dtm
import functools_and_itertools as fnit
import lambda_and_functools as lfun
import os_and_io as oio
import threading_ as th


def test_abc_dog_speak() -> None:
    assert cab.Dog().speak() == "woof"


def test_dataclass_point() -> None:
    p = cab.Point(1.0, 2.0)
    assert p.x == 1.0 and p.y == 2.0


def test_enum_color() -> None:
    assert cab.Color.RED.value == 1


def test_total_ordering_version() -> None:
    assert fnit.Version((1,)) < fnit.Version((2,))


def test_property_c() -> None:
    o = cab.C()
    o.x = 3
    assert o.x == 3


def test_misc_lru_square() -> None:
    pytest.importorskip("cachetools")
    import misc
    assert misc.expensive(6) == 36


def test_misc_file_sha256(tmp_path: Path) -> None:
    pytest.importorskip("cachetools")
    import misc
    p = tmp_path / "f.bin"
    data = b"hello world"
    p.write_bytes(data)
    want = hashlib.sha256(data).hexdigest()
    assert misc.file_sha256(str(p)) == want


def test_functools_fib_cached() -> None:
    assert fnit.fib(10) == 55


def test_itertools_chain_flat() -> None:
    assert fnit.flat == [1, 2, 3, 0, 1]


def test_lambda_singledispatch() -> None:
    assert lfun.dump("x") == "x"
    assert lfun.dump(7) == "int:7"


def test_os_and_io_csv_in_memory() -> None:
    assert "a" in oio.csv_text and "x" in oio.csv_text
    assert "col1" in oio.csv_text2


def test_json_loaded() -> None:
    pytest.importorskip("yaml")
    pytest.importorskip("ruamel.yaml")
    import json_and_yaml as jy
    assert jy.loaded_json["user"] == "Alex"


def test_yaml_loaded() -> None:
    pytest.importorskip("yaml")
    pytest.importorskip("ruamel.yaml")
    import json_and_yaml as jy
    assert jy.loaded_yaml is not None


def test_datetime_iso_has_tz() -> None:
    assert dtm.dt.tzinfo is not None


def test_numpy_shape_and_inv() -> None:
    pytest.importorskip("numpy")
    import numpy_ as npx
    assert npx.array_from_data.shape == (1, 3)
    assert npx.inv.shape == (2, 2)


def test_pandas_and_polars_frames() -> None:
    pytest.importorskip("pandas")
    pytest.importorskip("polars")
    import pandas_and_polars as pap
    assert "column_a" in pap.df.columns
    assert pap.pl_filt.height >= 1


def test_threading_work_pure() -> None:
    assert th.work(5) == 25


def test_xml_parse_if_xmltodict_installed() -> None:
    pytest.importorskip("xmltodict")
    import xml_and_dicts as xd
    assert "root" in xd.as_dict
