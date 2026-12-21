"""Test module."""

from pathlib import Path

from pyrig.core.subprocesses import Args

from pyrig_webapp.rig.tools.host import Host


class TestHost:
    """Test class."""

    def test_change_directory_args(self) -> None:
        """Test method."""
        assert tuple(Host.I.change_directory_args("project")) == ("cd", "project")

    def test_dev_dependencies(self) -> None:
        """Test method."""
        assert Host.I.dev_dependencies() == ()

    def test_enable_service_args(self) -> None:
        """Test method."""
        assert tuple(
            Host.I.enable_service_args(service="app", user=True, now=True),
        ) == (
            "systemctl",
            "--user",
            "enable",
            "--now",
            "app",
        )
        assert tuple(Host.I.enable_service_args(service="app")) == (
            "systemctl",
            "enable",
            "app",
        )

    def test_file_reader_args(self) -> None:
        """Test method."""
        assert tuple(Host.I.file_reader_args("file")) == ("cat", "file")

    def test_file_synchronizer(self) -> None:
        """Test method."""
        assert Host.I.file_synchronizer() == "rsync"

    def test_file_synchronizer_args(self) -> None:
        """Test method."""
        assert tuple(
            Host.I.file_synchronizer_args(
                "source",
                "destination",
                archive=True,
                relative=True,
                delete=True,
                transport=Args("ssh", "-T"),
            ),
        ) == (
            "rsync",
            "--archive",
            "--relative",
            "--delete",
            '--rsh="ssh -T"',
            "source",
            "destination",
        )
        assert tuple(Host.I.file_synchronizer_args("source")) == ("rsync", "source")

    def test_file_writer_args(self) -> None:
        """Test method."""
        assert tuple(Host.I.file_writer_args("file")) == ("tee", "file")

    def test_firewall_args(self) -> None:
        """Test method."""
        assert tuple(Host.I.firewall_args()) == ("nft",)
        assert tuple(Host.I.firewall_args("--check", file=Path("rules.nft"))) == (
            "nft",
            "--check",
            "--file=rules.nft",
        )

    def test_firewall_dir(self) -> None:
        """Test method."""
        assert Host.I.firewall_dir() == Path("/etc/nftables.d")

    def test_firewall_manager_args(self) -> None:
        """Test method."""
        assert tuple(Host.I.firewall_manager_args(file=Path("rules"))) == (
            "iptables-restore",
            "rules",
        )
        assert tuple(Host.I.firewall_manager_args(file=Path("rules"), wait=True)) == (
            "iptables-restore",
            "--wait",
            "rules",
        )
        assert tuple(
            Host.I.firewall_manager_args(file=Path("rules"), noflush=True),
        ) == (
            "iptables-restore",
            "--noflush",
            "rules",
        )
        assert tuple(
            Host.I.firewall_manager_args(
                "--test",
                file=Path("rules"),
                ipv6=True,
                wait=True,
                noflush=True,
            ),
        ) == (
            "ip6tables-restore",
            "--wait",
            "--noflush",
            "--test",
            "rules",
        )

    def test_firewall_manager_dir(self) -> None:
        """Test method."""
        assert Host.I.firewall_manager_dir() == Path("/etc/iptables")

    def test_group(self) -> None:
        """Test method."""
        assert Host.I.group() == "tooling"

    def test_http_client(self) -> None:
        """Test method."""
        assert Host.I.http_client() == "curl"

    def test_http_client_args(self) -> None:
        """Test method."""
        assert tuple(
            Host.I.http_client_args(
                "https://example.com",
                location=True,
                silent=True,
                show_error=True,
                fail=True,
            ),
        ) == (
            "curl",
            "--location",
            "--silent",
            "--show-error",
            "--fail",
            "https://example.com",
        )
        assert tuple(Host.I.http_client_args()) == ("curl",)

    def test_image_url(self) -> None:
        """Test method."""
        assert Host.I.image_url() == (
            "https://img.shields.io/badge/ubuntu-E95420?logo=ubuntu&logoColor=white"
        )

    def test_install_packages_args(self) -> None:
        """Test method."""
        assert tuple(Host.I.install_packages_args("curl")) == (
            "apt-get",
            "install",
            "--yes",
            "curl",
        )

    def test_install_python_tools_args(self) -> None:
        """Test method."""
        assert tuple(Host.I.install_python_tools_args("example", global_=True)) == (
            "pipx",
            "install",
            "--global",
            "example",
        )
        assert tuple(Host.I.install_python_tools_args("example")) == (
            "pipx",
            "install",
            "example",
        )

    def test_install_system_packages_args(self) -> None:
        """Test method."""
        assert tuple(Host.I.install_system_packages_args()) == (
            "apt-get",
            "install",
            "--yes",
            "curl",
            "iptables",
            "nftables",
            "pipx",
            "podman",
            "rsync",
            "systemd",
        )

    def test_install_system_python_tools_args(self) -> None:
        """Test method."""
        assert tuple(Host.I.install_system_python_tools_args()) == (
            "pipx",
            "install",
            "--global",
            "podman-compose",
        )
        assert tuple(Host.I.install_system_python_tools_args("--force")) == (
            "pipx",
            "install",
            "--global",
            "--force",
            "podman-compose",
        )

    def test_linger_args(self) -> None:
        """Test method."""
        assert tuple(Host.I.linger_args("user")) == (
            "loginctl",
            "enable-linger",
            "user",
        )

    def test_link_url(self) -> None:
        """Test method."""
        assert Host.I.link_url() == "https://ubuntu.com/server/docs/"

    def test_login_manager(self) -> None:
        """Test method."""
        assert Host.I.login_manager() == "loginctl"

    def test_login_manager_args(self) -> None:
        """Test method."""
        assert tuple(Host.I.login_manager_args("show-user")) == (
            "loginctl",
            "show-user",
        )

    def test_loopback_ip(self) -> None:
        """Test method."""
        assert Host.I.loopback_ip() == "127.0.0.1"

    def test_make_directory_args(self) -> None:
        """Test method."""
        assert tuple(Host.I.make_directory_args("dir", parents=True)) == (
            "mkdir",
            "--parents",
            "dir",
        )
        assert tuple(Host.I.make_directory_args("dir")) == ("mkdir", "dir")

    def test_make_temp_args(self) -> None:
        """Test method."""
        assert tuple(Host.I.make_temp_args(directory=True)) == ("mktemp", "--directory")
        assert tuple(Host.I.make_temp_args()) == ("mktemp",)

    def test_name(self) -> None:
        """Test method."""
        assert Host.I.name() == "ubuntu"

    def test_package_manager(self) -> None:
        """Test method."""
        assert Host.I.package_manager() == "apt-get"

    def test_package_manager_args(self) -> None:
        """Test method."""
        assert tuple(Host.I.package_manager_args("update")) == ("apt-get", "update")

    def test_python_installer(self) -> None:
        """Test method."""
        assert Host.I.python_installer() == "pipx"

    def test_python_installer_args(self) -> None:
        """Test method."""
        assert tuple(Host.I.python_installer_args("list")) == ("pipx", "list")

    def test_remote_shell(self) -> None:
        """Test method."""
        assert Host.I.remote_shell() == "ssh"

    def test_remote_shell_args(self) -> None:
        """Test method."""
        assert tuple(
            Host.I.remote_shell_args(
                "user@host",
                private_key_file=Path("key"),
                known_hosts_file=Path("known-hosts"),
                disable_terminal=True,
            ),
        ) == (
            "ssh",
            "-T",
            "-i",
            "key",
            "-o",
            "StrictHostKeyChecking=yes",
            "-o",
            "UserKnownHostsFile=known-hosts",
            "user@host",
        )
        assert "-T" not in Host.I.remote_shell_args(
            private_key_file=Path("key"),
            known_hosts_file=Path("known-hosts"),
        )

    def test_remove_files_args(self) -> None:
        """Test method."""
        assert tuple(Host.I.remove_files_args("dir", recursive=True, force=True)) == (
            "rm",
            "--recursive",
            "--force",
            "dir",
        )
        assert tuple(Host.I.remove_files_args("file")) == ("rm", "file")

    def test_remove_unused_packages_args(self) -> None:
        """Test method."""
        assert tuple(Host.I.remove_unused_packages_args(purge=True)) == (
            "apt-get",
            "autoremove",
            "--purge",
            "--yes",
        )
        assert tuple(Host.I.remove_unused_packages_args()) == (
            "apt-get",
            "autoremove",
            "--yes",
        )

    def test_scan_keys_args(self) -> None:
        """Test method."""
        assert tuple(Host.I.scan_keys_args("example.com")) == (
            "ssh-keyscan",
            "example.com",
        )

    def test_service_dir(self) -> None:
        """Test method."""
        assert Host.I.service_dir() == Path("/etc/systemd/system")

    def test_service_manager(self) -> None:
        """Test method."""
        assert Host.I.service_manager() == "systemctl"

    def test_service_manager_args(self) -> None:
        """Test method."""
        assert tuple(Host.I.service_manager_args("status", user=True)) == (
            "systemctl",
            "--user",
            "status",
        )
        assert tuple(Host.I.service_manager_args("status")) == ("systemctl", "status")

    def test_set_file_creation_mask_args(self) -> None:
        """Test method."""
        assert tuple(Host.I.set_file_creation_mask_args("077")) == ("umask", "077")

    def test_set_shell_handler_args(self) -> None:
        """Test method."""
        assert tuple(Host.I.set_shell_handler_args("cleanup", "EXIT")) == (
            "trap",
            "cleanup",
            "EXIT",
        )

    def test_sudo_args(self) -> None:
        """Test method."""
        assert tuple(Host.I.sudo_args("command")) == ("sudo", "command")
        assert tuple(Host.I.sudo_args("command", preserve_env=("FIRST", "SECOND"))) == (
            "sudo",
            '--preserve-env="FIRST,SECOND"',
            "command",
        )
        assert tuple(Host.I.sudo_args("command", preserve_env=iter(["FIRST"]))) == (
            "sudo",
            '--preserve-env="FIRST"',
            "command",
        )
        assert tuple(Host.I.sudo_args("command", preserve_env=iter(()))) == (
            "sudo",
            "command",
        )

    def test_system_packages(self) -> None:
        """Test method."""
        assert Host.I.system_packages() == (
            "rsync",
            "curl",
            "iptables",
            "nftables",
            "systemd",
            "podman",
            "pipx",
        )

    def test_system_python_tools(self) -> None:
        """Test method."""
        assert Host.I.system_python_tools() == ("podman-compose",)

    def test_update_packages_args(self) -> None:
        """Test method."""
        assert tuple(Host.I.update_packages_args()) == ("apt-get", "update")

    def test_upgrade_packages_args(self) -> None:
        """Test method."""
        assert tuple(Host.I.upgrade_packages_args()) == ("apt-get", "upgrade", "--yes")

    def test_upgrade_python_tools_args(self) -> None:
        """Test method."""
        assert tuple(Host.I.upgrade_python_tools_args(global_=True)) == (
            "pipx",
            "upgrade-all",
            "--global",
        )
        assert tuple(Host.I.upgrade_python_tools_args()) == ("pipx", "upgrade-all")
