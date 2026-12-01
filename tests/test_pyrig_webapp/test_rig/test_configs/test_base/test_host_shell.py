"""Test module."""

from pathlib import Path

from pyrig_webapp.rig.configs.host.configure import ConfigureHostShellConfigFile


class TestHostShellConfigFile:
    """Test class."""

    def test_parent_path(self) -> None:
        """Test method."""
        assert ConfigureHostShellConfigFile.I.parent_path() == Path("scripts/host")
