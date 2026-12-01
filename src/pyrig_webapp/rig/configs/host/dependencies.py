"""Generate host dependency installation commands."""

from typing import override

from pyrig_webapp.rig.configs.base.host_shell import HostShellConfigFile
from pyrig_webapp.rig.tools.host import Host


class DependenciesHostShellConfigFile(HostShellConfigFile):
    """Generate a script to install system packages and Python deployment tools."""

    @override
    def script(self) -> str:
        """Return system and Python dependency installation commands."""
        return f"""{self.system_dependencies_script()}

{self.python_dependencies_script()}
"""

    @override
    def stem(self) -> str:
        """Return the dependency script filename stem."""
        return "dependencies"

    def python_dependencies_script(self) -> str:
        """Return commands to upgrade and install Python tools system-wide."""
        upgrade_tools = Host.I.sudo_args(
            *Host.I.upgrade_python_tools_args(global_=True),
        )
        tools = Host.I.sudo_args(
            *Host.I.install_system_python_tools_args(),
        )
        return f"""{upgrade_tools}
{tools.multiline()}"""

    def system_dependencies_script(self) -> str:
        """Return commands to update packages and install system dependencies."""
        packages = Host.I.sudo_args(*Host.I.install_system_packages_args())
        return f"""{Host.I.sudo_args(*Host.I.update_packages_args())}
{Host.I.sudo_args(*Host.I.upgrade_packages_args())}
{Host.I.sudo_args(*Host.I.remove_unused_packages_args(purge=True))}
{packages.multiline()}"""
