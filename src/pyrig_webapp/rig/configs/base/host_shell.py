"""Base configuration for host management shell scripts."""

from pathlib import Path
from typing import override

from pyrig.rig.configs.base.shell import ShellConfigFile


class HostShellConfigFile(ShellConfigFile):
    """Base configuration for scripts in the host scripts directory."""

    @override
    def parent_path(self) -> Path:
        """Return the host scripts directory."""
        return super().parent_path() / "host"
