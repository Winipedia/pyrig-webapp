"""Test module."""

from pyrig_webapp.rig.configs.host.connect import ConnectHostShellConfigFile


class TestConnectHostShellConfigFile:
    """Test class."""

    def test_connection_args(self) -> None:
        """Test method."""
        assert tuple(
            ConnectHostShellConfigFile.I.connection_args(disable_terminal=True),
        ) == (
            "ssh",
            "-T",
            "-i",
            '"${SSH_PRIVATE_KEY}"',
            "-o",
            "StrictHostKeyChecking=yes",
            "-o",
            'UserKnownHostsFile="${known_hosts}"',
            '"${ssh_target}"',
            "bash",
        )

    def test_connection_settings(self) -> None:
        """Test method."""
        assert ConnectHostShellConfigFile.I.connection_settings() == (
            'ssh_target="${SSH_USER}@${SSH_HOST}"\n'
            'known_hosts="$(mktemp)"\n'
            'ssh-keyscan "${SSH_HOST}" >"${known_hosts}"'
        )

    def test_env_var_host(self) -> None:
        """Test method."""
        assert ConnectHostShellConfigFile.I.env_var_host() == "SSH_HOST"

    def test_env_var_private_key(self) -> None:
        """Test method."""
        assert ConnectHostShellConfigFile.I.env_var_private_key() == "SSH_PRIVATE_KEY"

    def test_env_var_user(self) -> None:
        """Test method."""
        assert ConnectHostShellConfigFile.I.env_var_user() == "SSH_USER"

    def test_file_sync_args(self) -> None:
        """Test method."""
        assert tuple(ConnectHostShellConfigFile.I.file_sync_args()) == (
            "rsync",
            "--archive",
            "--relative",
            "--delete",
            (
                '--rsh="ssh -i ${SSH_PRIVATE_KEY} -o StrictHostKeyChecking=yes '
                '-o UserKnownHostsFile=${known_hosts}"'
            ),
            "--",
            '"${@:2}"',
            '"${ssh_target}:$1"',
        )

    def test_func_project_run(self) -> None:
        """Test method."""
        assert ConnectHostShellConfigFile.I.func_project_run() == "project_run"

    def test_func_project_sync(self) -> None:
        """Test method."""
        assert ConnectHostShellConfigFile.I.func_project_sync() == "project_sync"

    def test_func_run(self) -> None:
        """Test method."""
        assert ConnectHostShellConfigFile.I.func_run() == "run"

    def test_func_run_file(self) -> None:
        """Test method."""
        assert ConnectHostShellConfigFile.I.func_run_file() == "run_file"

    def test_func_sync(self) -> None:
        """Test method."""
        assert ConnectHostShellConfigFile.I.func_sync() == "sync"

    def test_project_directory(self) -> None:
        """Test method."""
        assert ConnectHostShellConfigFile.I.project_directory() == "pyrig-webapp"

    def test_project_run_args(self) -> None:
        """Test method."""
        assert tuple(ConnectHostShellConfigFile.I.project_run_args("command")) == (
            "project_run",
            "command",
        )

    def test_project_sync_args(self) -> None:
        """Test method."""
        assert tuple(ConnectHostShellConfigFile.I.project_sync_args("file")) == (
            "project_sync",
            "file",
        )

    def test_required_env_vars(self) -> None:
        """Test method."""
        assert ConnectHostShellConfigFile.I.required_env_vars() == (
            "SSH_HOST",
            "SSH_PRIVATE_KEY",
            "SSH_USER",
        )

    def test_run_args(self) -> None:
        """Test method."""
        assert tuple(ConnectHostShellConfigFile.I.run_args("command")) == (
            "run",
            "command",
        )

    def test_run_file_args(self) -> None:
        """Test method."""
        assert tuple(ConnectHostShellConfigFile.I.run_file_args("file")) == (
            "run_file",
            "file",
        )

    def test_run_functions(self) -> None:
        """Test method."""
        functions = ConnectHostShellConfigFile.I.run_functions()
        assert "run() {" in functions
        assert 'bash <<<"$1"' in functions
        assert "run_file() {" in functions
        assert 'run "$(<"$1")"' in functions
        assert "project_run() {" in functions
        assert 'run "cd pyrig-webapp && $1"' in functions

    def test_script(self) -> None:
        """Test method."""
        script = ConnectHostShellConfigFile.I.script()
        assert 'ssh_target="${SSH_USER}@${SSH_HOST}"' in script
        assert "run() {" in script
        assert "project_sync() {" in script

    def test_stem(self) -> None:
        """Test method."""
        assert ConnectHostShellConfigFile.I.stem() == "connect"

    def test_sync_args(self) -> None:
        """Test method."""
        assert tuple(ConnectHostShellConfigFile.I.sync_args("file")) == ("sync", "file")

    def test_sync_functions(self) -> None:
        """Test method."""
        functions = ConnectHostShellConfigFile.I.sync_functions()
        assert "sync() {" in functions
        assert "rsync --archive --relative --delete" in functions
        assert 'sync "pyrig-webapp/" "$@"' in functions

    def test_target_var(self) -> None:
        """Test method."""
        assert ConnectHostShellConfigFile.I.target_var() == "ssh_target"

    def test_var_known_hosts(self) -> None:
        """Test method."""
        assert ConnectHostShellConfigFile.I.var_known_hosts() == "known_hosts"
