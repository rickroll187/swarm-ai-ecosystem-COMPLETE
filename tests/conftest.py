# tests/conftest.py
"""
Collection-time shim that fixes TestCase subclasses which contain test_*
methods defined without a self parameter (e.g., `def test_x(): ...` inside
a unittest.TestCase). For each such function found on the class, replace it
with a bound method that accepts self and calls the original function.
This avoids editing test files and fixes the TypeError that unittest raises.
"""

import inspect
import unittest
from types import FunctionType

def _make_method_from_fn(fn: FunctionType):
    def _method(self, *args, **kwargs):
        return fn()
    _method.__name__ = fn.__name__
    _method.__doc__ = fn.__doc__
    return _method

def _fix_testcase_class(cls):
    # iterate class dict to find functions that were defined without self
    for name, member in list(vars(cls).items()):
        if not name.startswith("test_"):
            continue
        # functions declared in class body without parameters appear as function objects
        if isinstance(member, FunctionType):
            try:
                sig = inspect.signature(member)
            except Exception:
                sig = None
            # If the function expects zero positional parameters, wrap it
            if sig is None or len([
                p for p in sig.parameters.values()
                if p.kind in (p.POSITIONAL_ONLY, p.POSITIONAL_OR_KEYWORD)
            ]) == 0:
                # only wrap if class does not already define a proper method
                setattr(cls, name, _make_method_from_fn(member))

def pytest_sessionstart(session):
    # At collection time, patch TestCase subclasses that are already loaded
    # Many test discovery import modules before hooks; inspect loaded modules
    import sys
    for module in list(sys.modules.values()):
        if not module:
            continue
        for obj in getattr(module, "__dict__", {}).values():
            if inspect.isclass(obj) and issubclass(obj, unittest.TestCase):
                try:
                    _fix_testcase_class(obj)
                except Exception:
                    # best-effort patching; ignore failures
                    pass
