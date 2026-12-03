"""Test module."""

from pathlib import Path

from pyrig_webapp.rig.configs.web_app.main import MainConfigFile


class TestMainConfigFile:
    """Test class."""

    def test_app_assignment(self) -> None:
        """Test method."""
        assert MainConfigFile.I.app_assignment() == "app = rx.App("

    def test_content(self) -> None:
        """Test method."""
        expected = '''"""Project entry point."""

import reflex as rx


def index() -> rx.Component:
    """A simple page."""
    return rx.el.p("Hello, World!")


app = rx.App()
app.add_page(index)
'''
        assert MainConfigFile.I.content() == expected

    def test_has_app(self) -> None:
        """Test method."""
        assert MainConfigFile.I.has_app()

    def test_is_correct(self) -> None:
        """Test method."""
        assert MainConfigFile.I.is_correct()

    def test_parent_path(self) -> None:
        """Test method."""
        assert MainConfigFile.I.parent_path() == Path("src/pyrig_webapp")

    def test_stem(self) -> None:
        """Test method."""
        assert MainConfigFile.I.stem() == "main"
