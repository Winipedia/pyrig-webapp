"""Scaffold web application configuration in the target project root."""

from pathlib import Path
from typing import override

import reflex as rx
from pyrig.rig.configs.base.python import PythonConfigFile
from pyrig.rig.tools.packages.manager import PackageManager

from pyrig_webapp.rig.configs.web_app.entry_point import EntryPointConfigFile
from pyrig_webapp.rig.tools.web_app.framework import WebAppFramework


class WebAppConfigFile(PythonConfigFile):
    """Manage a Reflex configuration for the target project."""

    @override
    def content(self) -> str:
        """Return a Reflex configuration for the target project's app module."""
        return f'''"""Configuration for the web application."""

import {rx.__name__} as {WebAppFramework.I.module_alias()}

{self.config_assignment()}
    app_name="{PackageManager.I.package_name()}",
    app_module_import="{EntryPointConfigFile.I.module_name()}",
)
'''

    @override
    def is_correct(self) -> bool:
        """Return whether the file contains a Reflex config assignment."""
        return self.has_config()

    @override
    def parent_path(self) -> Path:
        """Return the project root."""
        return Path()

    @override
    def stem(self) -> str:
        """Return the Reflex configuration filename stem."""
        return "rxconfig"

    def has_config(self) -> bool:
        """Return whether the file contains a Reflex config assignment."""
        return self.config_assignment() in self.read_content()

    def config_assignment(self) -> str:
        """Return the config assignment prefix."""
        return f"config = {WebAppFramework.I.module_alias()}.{rx.Config.__name__}("
