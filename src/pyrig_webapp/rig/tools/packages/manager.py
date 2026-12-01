"""Package manager commands for installing deployment tools."""

from pyrig.core.subprocesses import Args
from pyrig.rig.tools.packages.manager import PackageManager as BasePackageManager
from pyrig_containers.rig.tools.containers.engine import ContainerEngine

from pyrig_webapp.rig.tools.host import Host


class PackageManager(BasePackageManager):
    """Extend the package manager with user tool installation commands."""

    def install_script_args(self, *args: str) -> Args:
        """Return the command downloading the package manager installer.

        Args:
            *args: Additional HTTP client arguments before the installer URL.

        Returns:
            The command and its arguments.
        """
        return Host.I.http_client_args(
            *args,
            self.install_script_url(),
            location=True,
            silent=True,
            show_error=True,
            fail=True,
        )

    def install_system_tools_args(self, *args: str) -> tuple[Args, ...]:
        """Return an install command for each system tool, sorted by name.

        Args:
            *args: Additional tool install arguments passed to each command.

        Returns:
            The install commands in tool name order.
        """
        return tuple(
            self.tool_install_args(*args, tool) for tool in sorted(self.system_tools())
        )

    def tool_upgrade_args(self, *args: str, all_: bool = False) -> Args:
        """Return a command upgrading user tools.

        Args:
            *args: Additional upgrade arguments, including tool names.
            all_: Upgrade all installed tools.

        Returns:
            The command and its arguments.
        """
        return self.tool_args("upgrade", *(("--all",) if all_ else ()), *args)

    def install_script_url(self) -> str:
        """Return the package manager installer URL."""
        return f"https://astral.sh/{self.name()}/install.sh"

    def system_tools(self) -> tuple[str, ...]:
        """Return the Python tools needed for deployment."""
        return (ContainerEngine.I.compose_provider(),)

    def tool_install_args(self, *args: str) -> Args:
        """Return a command installing a user tool.

        Args:
            *args: Tool install arguments, including the tool name.

        Returns:
            The command and its arguments.
        """
        return self.tool_args("install", *args)

    def tool_args(self, *args: str) -> Args:
        """Return a package manager tool command.

        Args:
            *args: Arguments following the tool subcommand.

        Returns:
            The command and its arguments.
        """
        return self.args("tool", *args)
