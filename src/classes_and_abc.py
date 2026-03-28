import abc
from dataclasses import dataclass
from enum import Enum
from typing import Protocol


# --- ABC (inherit + implement) ---
class Animal(abc.ABC):
    @abc.abstractmethod
    def speak(self) -> str:
        raise NotImplementedError


class Dog(Animal):
    def speak(self) -> str:
        return "woof"


# --- Protocol (structural) ---
class Drawable(Protocol):
    def draw(self) -> None: ...


# --- dataclass ---
@dataclass(frozen=True)
class Point:
    x: float
    y: float


# --- Enum ---
class Color(Enum):
    RED = 1
    GREEN = 2


# --- property ---
class C:
    def __init__(self) -> None:
        self._x: int = 0

    @property
    def x(self) -> int:
        return self._x

    @x.setter
    def x(self, v: int) -> None:
        self._x = v


# --- custom ABC metaclass (rare) ---
class PluginMeta(abc.ABCMeta):
    pass


class BasePlugin(metaclass=PluginMeta):
    @abc.abstractmethod
    def run(self) -> None:
        raise NotImplementedError
