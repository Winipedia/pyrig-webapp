"""Scaffold the target project's Reflex app entry point."""

from pathlib import Path
from typing import override

import reflex as rx
from pyrig.rig.configs.base.python import PythonPackageConfigFile
from pyrig.rig.tools.packages.manager import PackageManager

from pyrig_webapp.rig.tools.web_app.framework import WebAppFramework


class EntryPointConfigFile(PythonPackageConfigFile):
    """Scaffold a Reflex app entry-point module."""

    @override
    def content(self) -> str:
        """Return the starter Reflex app module."""
        return f'''"""Project entry point."""

import {rx.__name__} as {WebAppFramework.I.module_alias()}


def index() -> {WebAppFramework.I.module_alias()}.{rx.Component.__name__}:
    """A simple page."""
    return {WebAppFramework.I.module_alias()}.el.p("Hello, World!")


{self.app_assignment()})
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
        """Return the app entry-point filename stem."""
        return "app"

    def has_app(self) -> bool:
        """Return whether the module contains a Reflex app assignment."""
        return self.app_assignment() in self.read_content()

    def app_assignment(self) -> str:
        """Return the app assignment prefix."""
        return f"app = {WebAppFramework.I.module_alias()}.{rx.App.__name__}("
