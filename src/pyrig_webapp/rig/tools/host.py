"""Host system command integration."""

from collections.abc import Iterable
from pathlib import Path
from typing import override

from pyrig.core.subprocesses import Args
from pyrig.rig.tools.base.tool import Group, Tool
from pyrig_containers.rig.tools.containers.engine import ContainerEngine


class Host(Tool):
    """Build Ubuntu host management commands and provide badge metadata."""

    @override
    def dev_dependencies(self) -> tuple[str, ...]:
        """Return no Python dependencies for host commands."""
        return ()

    @override
    def group(self) -> str:
        """Return the tooling group."""
        return Group.TOOLING

    @override
    def image_url(self) -> str:
        """Return the host tooling badge image URL."""
        return f"https://img.shields.io/badge/{self.shield_name()}-E95420?logo=ubuntu&logoColor=white"

    @override
    def link_url(self) -> str:
        """Return the Ubuntu Server documentation URL."""
        return "https://ubuntu.com/server/docs/"

    @override
    def name(self) -> str:
        """Return the host system identifier."""
        return "ubuntu"

    def change_directory_args(self, *args: str) -> Args:
        """Return a command changing the current directory.

        Args:
            *args: Arguments passed to cd.

        Returns:
            The command and its arguments.
        """
        return Args("cd", *args)

    def enable_service_args(
        self,
        *args: str,
        service: str,
        user: bool = False,
        now: bool = False,
    ) -> Args:
        """Return a service manager command enabling a service.

        Args:
            *args: Additional arguments before the enable subcommand.
            service: Service unit to enable.
            user: Use the user service manager.
            now: Also start the service.

        Returns:
            The command and its arguments.
        """
        return self.service_manager_args(
            *args,
            "enable",
            *(("--now",) if now else ()),
            service,
            user=user,
        )

    def file_reader_args(self, *args: str) -> Args:
        """Return a command that copies files or standard input to stdout.

        Args:
            *args: Arguments passed to cat.

        Returns:
            The command and its arguments.
        """
        return Args("cat", *args)

    def file_synchronizer_args(
        self,
        *args: str,
        archive: bool = False,
        relative: bool = False,
        delete: bool = False,
        transport: Args | None = None,
    ) -> Args:
        """Return an rsync command.

        Args:
            *args: Additional rsync arguments, including source and destination.
            archive: Enable archive mode.
            relative: Preserve relative path components.
            delete: Delete extraneous files from the destination.
            transport: Remote shell command to use as the transport.

        Returns:
            The command and its arguments.
        """
        return Args(
            self.file_synchronizer(),
            *(("--archive",) if archive else ()),
            *(("--relative",) if relative else ()),
            *(("--delete",) if delete else ()),
            *((f'--rsh="{transport}"',) if transport is not None else ()),
            *args,
        )

    def file_writer_args(self, *args: str) -> Args:
        """Return a tee command that writes standard input to files and stdout.

        Args:
            *args: Arguments passed to tee, including output files.

        Returns:
            The command and its arguments.
        """
        return Args("tee", *args)

    def firewall_args(self, *args: str, file: Path | None = None) -> Args:
        """Return an nftables command.

        Args:
            *args: Additional nftables arguments before the file option.
            file: Rules file to load, if provided.

        Returns:
            The command and its arguments.
        """
        return Args(
            "nft",
            *args,
            *((f"--file={file.as_posix()}",) if file is not None else ()),
        )

    def firewall_dir(self) -> Path:
        """Return the directory for nftables rules."""
        return Path("/etc/nftables.d")

    def firewall_manager_args(
        self,
        *args: str,
        file: Path,
        ipv6: bool = False,
        wait: bool = False,
        noflush: bool = False,
    ) -> Args:
        """Return an iptables restore command.

        Args:
            *args: Additional arguments before the rules file.
            file: Rules file to load.
            ipv6: Use the IPv6 restore command.
            wait: Wait for the xtables lock.
            noflush: Do not flush the table before applying the rules.

        Returns:
            The command and its arguments.
        """
        return Args(
            "ip6tables-restore" if ipv6 else "iptables-restore",
            *(("--wait",) if wait else ()),
            *(("--noflush",) if noflush else ()),
            *args,
            file.as_posix(),
        )

    def firewall_manager_dir(self) -> Path:
        """Return the directory for iptables rules."""
        return Path("/etc/iptables")

    def http_client_args(
        self,
        *args: str,
        location: bool = False,
        silent: bool = False,
        show_error: bool = False,
        fail: bool = False,
    ) -> Args:
        """Return a curl command.

        Args:
            *args: Additional curl arguments, including URLs.
            location: Follow redirects.
            silent: Suppress progress and error messages.
            show_error: Show errors even in silent mode.
            fail: Treat HTTP error responses as failures.

        Returns:
            The command and its arguments.
        """
        return Args(
            self.http_client(),
            *(("--location",) if location else ()),
            *(("--silent",) if silent else ()),
            *(("--show-error",) if show_error else ()),
            *(("--fail",) if fail else ()),
            *args,
        )

    def install_system_packages_args(self, *args: str) -> Args:
        """Return an install command for all required system packages.

        Args:
            *args: Additional install arguments.

        Returns:
            The install command with packages in name order.
        """
        return self.install_packages_args(*args, *sorted(self.system_packages()))

    def install_system_python_tools_args(self, *args: str) -> Args:
        """Return an install command for all required Python tools.

        Args:
            *args: Additional pipx install arguments.

        Returns:
            The install command with tools in name order.
        """
        return self.install_python_tools_args(
            *args,
            *sorted(self.system_python_tools()),
            global_=True,
        )

    def linger_args(self, *args: str) -> Args:
        """Return a login manager command enabling user lingering.

        Args:
            *args: Additional arguments, such as user names.

        Returns:
            The command and its arguments.
        """
        return self.login_manager_args("enable-linger", *args)

    def loopback_ip(self) -> str:
        """Return the IPv4 loopback address."""
        return "127.0.0.1"

    def make_directory_args(self, *args: str, parents: bool = False) -> Args:
        """Return a directory creation command.

        Args:
            *args: Arguments passed to mkdir, including directory paths.
            parents: Create missing parent directories as needed.

        Returns:
            The command and its arguments.
        """
        return Args("mkdir", *(("--parents",) if parents else ()), *args)

    def make_temp_args(self, *args: str, directory: bool = False) -> Args:
        """Return a command creating a temporary file or directory.

        Args:
            *args: Additional arguments passed to mktemp.
            directory: Create a directory instead of a file.

        Returns:
            The command and its arguments.
        """
        return Args("mktemp", *(("--directory",) if directory else ()), *args)

    def remote_shell_args(
        self,
        *args: str,
        private_key_file: Path,
        known_hosts_file: Path,
        disable_terminal: bool = False,
    ) -> Args:
        """Return an SSH command with strict host key checking.

        Args:
            *args: Additional SSH arguments, including the target and command.
            private_key_file: Path to the SSH private key.
            known_hosts_file: Path to the known hosts file.
            disable_terminal: Disable pseudo-terminal allocation.

        Returns:
            The command and its arguments.
        """
        return Args(
            self.remote_shell(),
            *(("-T",) if disable_terminal else ()),
            "-i",
            private_key_file.as_posix(),
            "-o",
            "StrictHostKeyChecking=yes",
            "-o",
            f"UserKnownHostsFile={known_hosts_file.as_posix()}",
            *args,
        )

    def remove_files_args(
        self,
        *args: str,
        recursive: bool = False,
        force: bool = False,
    ) -> Args:
        """Return a command removing files or directories.

        Args:
            *args: Paths and additional arguments passed to rm.
            recursive: Remove directories recursively.
            force: Ignore nonexistent files and never prompt.

        Returns:
            The command and its arguments.
        """
        return Args(
            "rm",
            *(("--recursive",) if recursive else ()),
            *(("--force",) if force else ()),
            *args,
        )

    def remove_unused_packages_args(self, *args: str, purge: bool = False) -> Args:
        """Return a command removing automatically removable packages.

        Args:
            *args: Additional package manager arguments.
            purge: Also purge package configuration files.

        Returns:
            The command and its arguments.
        """
        return self.package_manager_args(
            "autoremove",
            *(("--purge",) if purge else ()),
            "--yes",
            *args,
        )

    def scan_keys_args(self, *args: str) -> Args:
        """Return a command fetching the public SSH host keys of a host.

        Args:
            *args: Hosts and additional arguments passed to ssh-keyscan.

        Returns:
            The command and its arguments.
        """
        return Args("ssh-keyscan", *args)

    def service_dir(self) -> Path:
        """Return the directory for system service units."""
        return Path("/etc/systemd/system")

    def set_file_creation_mask_args(self, *args: str) -> Args:
        """Return a command setting the file creation mask.

        Args:
            *args: Arguments passed to umask.

        Returns:
            The command and its arguments.
        """
        return Args("umask", *args)

    def set_shell_handler_args(self, *args: str) -> Args:
        """Return a command registering a shell event handler.

        Args:
            *args: Arguments passed to trap.

        Returns:
            The command and its arguments.
        """
        return Args("trap", *args)

    def sudo_args(self, *args: str, preserve_env: Iterable[str] = ()) -> Args:
        """Return a sudo command.

        Args:
            *args: Command and arguments to run with elevated privileges.
            preserve_env: Environment variable names to preserve.

        Returns:
            The command and its arguments.
        """
        return Args(
            "sudo",
            *((f'--preserve-env="{env}"',) if (env := ",".join(preserve_env)) else ()),
            *args,
        )

    def update_packages_args(self, *args: str) -> Args:
        """Return a command updating the package index.

        Args:
            *args: Additional package manager arguments.

        Returns:
            The command and its arguments.
        """
        return self.package_manager_args("update", *args)

    def upgrade_packages_args(self, *args: str) -> Args:
        """Return a command upgrading installed packages without prompting.

        Args:
            *args: Additional package manager arguments.

        Returns:
            The command and its arguments.
        """
        return self.package_manager_args("upgrade", "--yes", *args)

    def upgrade_python_tools_args(self, *args: str, global_: bool = False) -> Args:
        """Return a command upgrading all installed Python tools.

        Args:
            *args: Additional pipx upgrade arguments.
            global_: Upgrade globally installed tools.

        Returns:
            The command and its arguments.
        """
        return self.python_installer_args(
            "upgrade-all",
            *(("--global",) if global_ else ()),
            *args,
        )

    def install_packages_args(self, *args: str) -> Args:
        """Return a command installing host packages without prompting.

        Args:
            *args: Additional package manager arguments, including package names.

        Returns:
            The command and its arguments.
        """
        return self.package_manager_args("install", "--yes", *args)

    def install_python_tools_args(self, *args: str, global_: bool = False) -> Args:
        """Return a pipx install command.

        Args:
            *args: Additional arguments, including the package to install.
            global_: Install for all users.

        Returns:
            The command and its arguments.
        """
        return self.python_installer_args(
            "install",
            *(("--global",) if global_ else ()),
            *args,
        )

    def login_manager_args(self, *args: str) -> Args:
        """Return a login manager command.

        Args:
            *args: Arguments passed to the login manager.

        Returns:
            The command and its arguments.
        """
        return Args(self.login_manager(), *args)

    def remote_shell(self) -> str:
        """Return the remote shell executable."""
        return "ssh"

    def service_manager_args(self, *args: str, user: bool = False) -> Args:
        """Return a service manager command.

        Args:
            *args: Arguments passed to the service manager.
            user: Use the user service manager.

        Returns:
            The command and its arguments.
        """
        return Args(self.service_manager(), *(("--user",) if user else ()), *args)

    def system_packages(self) -> tuple[str, ...]:
        """Return the required system packages."""
        return (
            self.file_synchronizer(),
            self.http_client(),
            "iptables",
            "nftables",
            "systemd",
            ContainerEngine.I.name(),
            self.python_installer(),
        )

    def system_python_tools(self) -> tuple[str, ...]:
        """Return the Python tools needed for deployment."""
        return (ContainerEngine.I.compose_provider(),)

    def file_synchronizer(self) -> str:
        """Return the file synchronization executable."""
        return "rsync"

    def http_client(self) -> str:
        """Return the HTTP client executable."""
        return "curl"

    def login_manager(self) -> str:
        """Return the login manager executable."""
        return "loginctl"

    def package_manager_args(self, *args: str) -> Args:
        """Return a host package manager command.

        Args:
            *args: Arguments passed to the package manager.

        Returns:
            The command and its arguments.
        """
        return Args(self.package_manager(), *args)

    def python_installer_args(self, *args: str) -> Args:
        """Return a Python application installer command.

        Args:
            *args: Arguments passed to the installer.

        Returns:
            The command and its arguments.
        """
        return Args(self.python_installer(), *args)

    def service_manager(self) -> str:
        """Return the service manager executable."""
        return "systemctl"

    def package_manager(self) -> str:
        """Return the host package manager executable."""
        return "apt-get"

    def python_installer(self) -> str:
        """Return the Python application installer executable."""
        return "pipx"
