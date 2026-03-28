from functools import cache, cached_property, cmp_to_key, partial, reduce, total_ordering, wraps
from itertools import accumulate, chain, combinations, count, cycle, groupby, islice, pairwise, permutations, product, repeat, tee, zip_longest
from typing import Any, Callable, Iterator


# --- functools.partial / reduce ---
def add(a: int, b: int) -> int:
    return a + b


add_five = partial(add, 5)
_ = add_five(10)
_ = reduce(lambda x, y: x * y, [1, 2, 3, 4], 1)


# --- functools.cache ---
@cache
def fib(n: int) -> int:
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


_ = fib(12)


# --- functools.wraps (decorators preserve metadata) ---
def logged(f: Callable[..., Any]) -> Callable[..., Any]:
    @wraps(f)
    def inner(*args: Any, **kwargs: Any) -> Any:
        return f(*args, **kwargs)
    return inner


# --- functools.cached_property ---
class Box:
    def __init__(self, w: int, h: int) -> None:
        self.w = w
        self.h = h

    @cached_property
    def area(self) -> int:
        return self.w * self.h


# --- functools.total_ordering ---
@total_ordering
class Version:
    def __init__(self, t: tuple[int, ...]) -> None:
        self.t = t

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Version) and self.t == other.t

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Version):
            return NotImplemented
        return self.t < other.t


# --- functools.cmp_to_key (legacy compare -> key) ---
def cmp_len(a: str, b: str) -> int:
    return len(a) - len(b)


sorted_by_cmp = sorted(["bb", "a", "ccc"], key=cmp_to_key(cmp_len))


# --- itertools.chain / from_iterable ---
flat = list(chain([1, 2], [3], range(2)))
flat2 = list(chain.from_iterable([[1, 2], [3, 4]]))


# --- itertools.cycle / repeat / count ---
c = list(islice(cycle("ab"), 5))
r = list(repeat(7, 3))
cnt = list(islice(count(10, 2), 4))


# --- itertools.groupby (input must be sorted by key) ---
rows = [("a", 1), ("a", 2), ("b", 3)]
groups = [(k, list(g)) for k, g in groupby(rows, key=lambda x: x[0])]


# --- itertools.product / permutations / combinations ---
p = list(product([0, 1], repeat=2))
perm = list(permutations([1, 2, 3], 2))
comb = list(combinations([1, 2, 3, 4], 2))


# --- itertools.islice / accumulate / pairwise ---
sl = list(islice(range(100), 5, 15, 2))
acc = list(accumulate([1, 2, 3, 4]))
pr = list(pairwise([10, 20, 30, 40]))


# --- itertools.tee / zip_longest ---
a, b = tee(iter([1, 2, 3]), 2)
_ = list(a)
_ = list(b)
z = list(zip_longest([1, 2], [1], fillvalue=0))


# --- Iterator typing ---
def gen() -> Iterator[int]:
    yield from chain([1], [2])
