"""Test module."""

import reflex as rx

from pyrig_webapp import app
from pyrig_webapp.app import index


def test_docstring() -> None:
    """Test function."""
    assert app.__doc__ == """Project entry point."""


def test_index() -> None:
    """Test function."""
    assert isinstance(index(), rx.Component)
