"""A deliberately small calculator app — the guinea pig for Self-Healing CI."""

from .core import add, divide, multiply, subtract
from .helpers import clamp

__all__ = ["add", "subtract", "multiply", "divide", "clamp"]
