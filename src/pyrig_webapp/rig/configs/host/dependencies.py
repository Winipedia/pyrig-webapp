"""Generate host dependency installation commands."""

from typing import override

from pyrig.core.subprocesses import Args

from pyrig_webapp.rig.configs.base.host_shell import HostShellConfigFile
from pyrig_webapp.rig.tools.host import Host
from pyrig_webapp.rig.tools.packages.manager import (
    PackageManager as WebAppPackageManager,
)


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
        """Return commands to install the package manager and its deployment tools."""
        tools = "\n".join(
            str(args) for args in WebAppPackageManager.I.install_system_tools_args()
        )
        return f"""{WebAppPackageManager.I.install_script_args()} | {Args("sh")}
export PATH="${{HOME}}/.local/bin:${{PATH}}"
{WebAppPackageManager.I.tool_upgrade_args(all_=True)}
{tools}"""

    def system_dependencies_script(self) -> str:
        """Return commands to update packages and install system dependencies."""
        packages = "\n".join(
            str(Host.I.sudo_args(*args))
            for args in Host.I.install_system_packages_args()
        )
        return f"""{Host.I.sudo_args(*Host.I.update_packages_args())}
{Host.I.sudo_args(*Host.I.upgrade_packages_args())}
{Host.I.sudo_args(*Host.I.remove_unused_packages_args(purge=True))}
{packages}"""
