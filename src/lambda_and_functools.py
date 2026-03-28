import operator
from functools import partial, reduce, singledispatch
from typing import Any


# --- partial ---
def add(a: int, b: int) -> int:
    return a + b


add_ten = partial(add, 10)
_ = add_ten(5)


# --- reduce ---
product = reduce(operator.mul, [1, 2, 3, 4], 1)


# --- singledispatch ---
@singledispatch
def dump(arg: Any) -> str:
    return str(arg)


@dump.register
def _(arg: int) -> str:
    return f"int:{arg}"


_ = dump("a")
_ = dump(3)


# --- sort key ---
items = ["bb", "a", "ccc"]
sorted_by_len = sorted(items, key=len)
