"""Test module."""

from pyrig_webapp.rig.configs.host.configure import ConfigureHostShellConfigFile


class TestConfigureHostShellConfigFile:
    """Test class."""

    def test_restart_service(self) -> None:
        """Test method."""
        assert (
            ConfigureHostShellConfigFile.I.restart_service() == "podman-restart.service"
        )

    def test_script(self) -> None:
        """Test method."""
        script = ConfigureHostShellConfigFile.I.script()
        assert "source scripts/host/connect.sh" in script
        assert "run_file scripts/host/dependencies.sh" in script
        assert "run_file scripts/host/forward-ports.sh" in script
        assert "run_file scripts/host/allow-ports.sh" in script
        assert "loginctl enable-linger" in script
        assert "systemctl --user enable --now podman-restart.service" in script
        assert "scripts/host/sync-files.sh" in script
        assert "scripts/host/env.sh" in script

    def test_stem(self) -> None:
        """Test method."""
        assert ConfigureHostShellConfigFile.I.stem() == "configure"
