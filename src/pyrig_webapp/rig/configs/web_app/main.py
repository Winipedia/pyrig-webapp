"""Scaffold the target project's Reflex app module."""

from pathlib import Path
from typing import override

import reflex as rx
from pyrig.rig.configs.base.python import PythonPackageConfigFile
from pyrig.rig.tools.packages.manager import PackageManager


class MainConfigFile(PythonPackageConfigFile):
    """Scaffold a Reflex app module."""

    @override
    def content(self) -> str:
        """Return the starter Reflex app module."""
        return f'''"""Project entry point."""

import {rx.__name__} as rx


def index() -> rx.{rx.Component.__name__}:
    """A simple page."""
    return rx.el.p("Hello, World!")


app = rx.{rx.App.__name__}()
app.add_page(index)
'''

    @override
    def is_correct(self) -> bool:
        """Return whether the app module contains a Reflex app assignment."""
        return self.has_app()

    @override
    def parent_path(self) -> Path:
        """Return the target project's package root."""
        return PackageManager.I.package_root()

    @override
    def stem(self) -> str:
        """Return the app module filename stem."""
        return "main"

    def has_app(self) -> bool:
        """Return whether the module contains an ``app = rx.App(`` assignment."""
        return f"app = rx.{rx.App.__name__}(" in self.read_content()
