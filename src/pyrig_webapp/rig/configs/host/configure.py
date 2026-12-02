"""Generate the remote host configuration entry point."""

from typing import override

from pyrig.rig.tools.linting.shell import ShellLinter
from pyrig_containers.rig.tools.containers.engine import ContainerEngine

from pyrig_webapp.rig.configs.base.host_shell import HostShellConfigFile
from pyrig_webapp.rig.configs.host.connect import ConnectHostShellConfigFile
from pyrig_webapp.rig.configs.host.dependencies import DependenciesHostShellConfigFile
from pyrig_webapp.rig.configs.host.env import EnvHostShellConfigFile
from pyrig_webapp.rig.configs.host.sync_files import SyncFilesHostShellConfigFile
from pyrig_webapp.rig.configs.web_app.allow_ports import (
    AllowPortsHostShellConfigFile,
)
from pyrig_webapp.rig.configs.web_app.forward_ports import (
    ForwardPortsHostShellConfigFile,
)
from pyrig_webapp.rig.tools.host import Host


class ConfigureHostShellConfigFile(HostShellConfigFile):
    """Generate a script to configure the remote host and synchronize files."""

    @override
    def script(self) -> str:
        """Return commands for host setup and deployment file synchronization.

        The script installs dependencies, configures port forwarding and
        firewall rules, enables user lingering and the container restart service,
        and syncs deployment files and the project environment.
        """
        dependencies_args = ConnectHostShellConfigFile.I.run_file_args(
            DependenciesHostShellConfigFile.I.path().as_posix(),
        )
        sync_files_args = ShellLinter.I.run_script_args(
            file=SyncFilesHostShellConfigFile.I.path(),
        )
        forward_ports_args = ConnectHostShellConfigFile.I.run_file_args(
            ForwardPortsHostShellConfigFile.I.path().as_posix(),
        )
        allow_ports_args = ConnectHostShellConfigFile.I.run_file_args(
            AllowPortsHostShellConfigFile.I.path().as_posix(),
        )
        enable_linger_args = ConnectHostShellConfigFile.I.run_args(
            f'"{Host.I.linger_args()}"',
        )
        enable_service_args = Host.I.enable_service_args(
            service=self.restart_service(),
            user=True,
            now=True,
        )
        restart_service_args = ConnectHostShellConfigFile.I.run_args(
            f'"{enable_service_args}"',
        )
        sync_env_args = ShellLinter.I.run_script_args(
            file=EnvHostShellConfigFile.I.path(),
        )
        return f"""source {ConnectHostShellConfigFile.I.path().as_posix()}

{dependencies_args}

{forward_ports_args}

{allow_ports_args}

{enable_linger_args}

{restart_service_args}

{sync_files_args}

{sync_env_args}
"""

    @override
    def stem(self) -> str:
        """Return the host configuration script filename stem."""
        return "configure"

    def restart_service(self) -> str:
        """Return the container restart service name."""
        return f"{ContainerEngine.I.name()}-restart.service"
