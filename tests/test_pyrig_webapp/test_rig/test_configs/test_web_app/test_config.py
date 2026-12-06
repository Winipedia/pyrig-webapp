"""Test module."""

from pathlib import Path

from pyrig_webapp.rig.configs.web_app.config import WebAppConfigFile
from pyrig_webapp.rig.configs.web_app.entry_point import EntryPointConfigFile
from pyrig_webapp.rig.tools.web_app.framework import WebAppFramework


class TestWebAppConfigFile:
    """Test class."""

    def test_config_assignment(self) -> None:
        """Test method."""
        assert WebAppConfigFile.I.config_assignment() == "config = rx.Config("

    def test_config_kwargs(self) -> None:
        """Test method."""
        assert WebAppConfigFile.I.config_kwargs() == {
            "app_name": '"pyrig_webapp"',
            "app_module_import": '"pyrig_webapp.app"',
        }

    def test_content(self) -> None:
        """Test method."""
        content = WebAppConfigFile.I.content()
        module_alias = WebAppFramework.I.module_alias()
        assert content
        assert isinstance(content, str)
        assert f"import reflex as {module_alias}" in content
        assert f"config = {module_alias}.Config(" in content
        assert 'app_name="pyrig_webapp"' in content
        assert f'app_module_import="{EntryPointConfigFile.I.module_name()}"' in content
        assert content.startswith(
            '"""Configuration for the web application."""',
        )

    def test_content_config_kwargs(self) -> None:
        """Test method."""
        assert (
            WebAppConfigFile.I.content_config_kwargs()
            == """app_name="pyrig_webapp",
    app_module_import="pyrig_webapp.app","""
        )

    def test_has_config(self) -> None:
        """Test method."""
        assert WebAppConfigFile.I.has_config()

    def test_is_correct(self) -> None:
        """Test method."""
        assert WebAppConfigFile.I.is_correct()

    def test_parent_path(self) -> None:
        """Test method."""
        assert WebAppConfigFile.I.parent_path() == Path()

    def test_stem(self) -> None:
        """Test method."""
        assert WebAppConfigFile.I.stem() == "rxconfig"
