"""Host system command integration."""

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

    def firewall_args(self, *args: str, path: Path | None = None) -> Args:
        """Return an nftables command.

        Args:
            *args: Additional nftables arguments before the file option.
            path: Rules file to load, if provided.

        Returns:
            The command and its arguments.
        """
        return Args(
            self.firewall_manager(),
            *args,
            *((f"--file={path.as_posix()}",) if path is not None else ()),
        )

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

    def install_system_packages_args(self, *args: str) -> tuple[Args, ...]:
        """Return an install command for each system package, sorted by name.

        Args:
            *args: Additional install arguments passed to each command.

        Returns:
            The install commands in package name order.
        """
        return tuple(
            self.install_packages_args(*args, package)
            for package in sorted(self.system_packages())
        )

    def linger_args(self, *args: str) -> Args:
        """Return a login manager command enabling user lingering.

        Args:
            *args: Additional arguments, such as user names.

        Returns:
            The command and its arguments.
        """
        return self.login_manager_args("enable-linger", *args)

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

    def sudo_args(self, *args: str) -> Args:
        """Return a sudo command.

        Args:
            *args: Command and arguments to run with elevated privileges.

        Returns:
            The command and its arguments.
        """
        return Args("sudo", *args)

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

    def firewall_manager(self) -> str:
        """Return the firewall manager executable."""
        return "nft"

    def install_packages_args(self, *args: str) -> Args:
        """Return a command installing host packages without prompting.

        Args:
            *args: Additional package manager arguments, including package names.

        Returns:
            The command and its arguments.
        """
        return self.package_manager_args("install", "--yes", *args)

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
            "nftables",
            "systemd",
            ContainerEngine.I.name(),
        )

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

    def service_manager(self) -> str:
        """Return the service manager executable."""
        return "systemctl"

    def package_manager(self) -> str:
        """Return the host package manager executable."""
        return "apt-get"
