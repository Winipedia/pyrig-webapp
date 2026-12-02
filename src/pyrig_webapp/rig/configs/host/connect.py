"""Generate shared SSH and rsync functions."""

from pathlib import Path
from typing import override

from pyrig.core.subprocesses import Args
from pyrig.rig.tools.linting.shell import ShellLinter
from pyrig.rig.tools.packages.manager import PackageManager

from pyrig_webapp.rig.configs.base.host_shell import HostShellConfigFile
from pyrig_webapp.rig.tools.host import Host


class ConnectHostShellConfigFile(HostShellConfigFile):
    """Generate shared SSH command and file synchronization functions."""

    @override
    def required_env_vars(self) -> tuple[str, ...]:
        """Return the SSH connection variables required by the script."""
        return (
            *super().required_env_vars(),
            self.env_var_host(),
            self.env_var_private_key(),
            self.env_var_user(),
        )

    @override
    def script(self) -> str:
        """Return the SSH target and remote command and synchronization functions."""
        return f"""{self.connection_settings()}

{self.run_functions()}

{self.sync_functions()}
"""

    @override
    def stem(self) -> str:
        """Return the connection script filename stem."""
        return "connect"

    def project_run_args(self, *args: str) -> Args:
        """Return a call to the remote project command function.

        Args:
            *args: Shell arguments for the function; the first is the command.

        Returns:
            The function name and arguments.
        """
        return Args(self.func_project_run(), *args)

    def project_sync_args(self, *args: str) -> Args:
        """Return a call to the remote project synchronization function.

        Args:
            *args: Shell arguments for the function, specifying files to sync.

        Returns:
            The function name and arguments.
        """
        return Args(self.func_project_sync(), *args)

    def run_file_args(self, *args: str) -> Args:
        """Return a call that runs a local script's contents on the remote host.

        Args:
            *args: Shell arguments for the function; the first is the local path.

        Returns:
            The function name and arguments.
        """
        return Args(self.func_run_file(), *args)

    def connection_settings(self) -> str:
        """Return shell code that sets the SSH target and scans the host key.

        The scanned key is stored in a temporary known hosts file.
        """
        known_hosts = self.var_known_hosts()
        host = self.env_var_host()
        known_hosts_ref = f'"${{{known_hosts}}}"'
        return f"""{self.target_var()}="${{{self.env_var_user()}}}@${{{host}}}"
{known_hosts}="$({Host.I.make_temp_args()})"
{Host.I.scan_keys_args(f'"${{{host}}}"')} >{known_hosts_ref}"""

    def run_functions(self) -> str:
        """Return functions for running remote shell commands."""
        change_directory = Host.I.change_directory_args(self.project_directory())
        project_command = f'"{change_directory} && $1"'
        return f"""{self.func_run()}() {{
  {self.connection_args(disable_terminal=True)} <<<"$1"
}}

{self.func_run_file()}() {{
  {self.run_args('"$(<"$1")"')}
}}

{self.func_project_run()}() {{
  {self.run_args(project_command)}
}}"""

    def sync_functions(self) -> str:
        """Return functions for syncing files to the remote host."""
        return f"""{self.func_sync()}() {{
  {self.file_sync_args()}
}}

{self.func_project_sync()}() {{
  {self.sync_args(f'"{self.project_directory()}/"', '"$@"')}
}}"""

    def connection_args(self, *args: str, disable_terminal: bool = False) -> Args:
        """Return an SSH command using the configured connection.

        Args:
            *args: Additional SSH arguments after the target and remote shell.
            disable_terminal: Disable pseudo-terminal allocation.

        Returns:
            The command and its arguments.
        """
        return Host.I.remote_shell_args(
            f'"${{{self.target_var()}}}"',
            ShellLinter.I.dialect(),
            *args,
            private_key_file=Path(f'"${{{self.env_var_private_key()}}}"'),
            known_hosts_file=Path(f'"${{{self.var_known_hosts()}}}"'),
            disable_terminal=disable_terminal,
        )

    def env_var_host(self) -> str:
        """Return the SSH host environment variable name."""
        return "SSH_HOST"

    def env_var_user(self) -> str:
        """Return the SSH user environment variable name."""
        return "SSH_USER"

    def file_sync_args(self, *args: str) -> Args:
        """Return an rsync command using SSH and the sync function's arguments.

        Args:
            *args: Additional rsync arguments before the source and destination.

        Returns:
            The command and its arguments, including shell parameter expansions.
        """
        transport = Host.I.remote_shell_args(
            private_key_file=Path(f"${{{self.env_var_private_key()}}}"),
            known_hosts_file=Path(f"${{{self.var_known_hosts()}}}"),
        )
        return Host.I.file_synchronizer_args(
            *args,
            "--",
            '"${@:2}"',
            f'"${{{self.target_var()}}}:$1"',
            transport=transport,
            archive=True,
            relative=True,
            delete=True,
        )

    def func_project_run(self) -> str:
        """Return the project command function name."""
        return "project_run"

    def func_project_sync(self) -> str:
        """Return the project synchronization function name."""
        return "project_sync"

    def func_run_file(self) -> str:
        """Return the local-file execution function name."""
        return "run_file"

    def project_directory(self) -> str:
        """Return the remote project directory name derived from the project name."""
        return PackageManager.I.project_name()

    def run_args(self, *args: str) -> Args:
        """Return a call to the remote command function.

        Args:
            *args: Shell arguments for the function; the first is the command.

        Returns:
            The function name and arguments.
        """
        return Args(self.func_run(), *args)

    def sync_args(self, *args: str) -> Args:
        """Return a call to the file synchronization function.

        Args:
            *args: Shell arguments for the function; the first is the remote
                destination and the rest are source paths.

        Returns:
            The function name and arguments.
        """
        return Args(self.func_sync(), *args)

    def env_var_private_key(self) -> str:
        """Return the SSH private key environment variable name."""
        return "SSH_PRIVATE_KEY"

    def func_run(self) -> str:
        """Return the remote command function name."""
        return "run"

    def func_sync(self) -> str:
        """Return the synchronization function name."""
        return "sync"

    def target_var(self) -> str:
        """Return the SSH target shell variable name."""
        return "ssh_target"

    def var_known_hosts(self) -> str:
        """Return the shell variable name holding the known hosts file path."""
        return "known_hosts"
