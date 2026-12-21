"""Test module."""

from pyrig_webapp.rig.configs.host.env import EnvHostShellConfigFile


class TestEnvHostShellConfigFile:
    """Test class."""

    def test_env_file_content(self) -> None:
        """Test method."""
        assert (
            EnvHostShellConfigFile.I.env_file_content()
            == "BIND_IP=${BIND_IP}\nSITE_ADDRESS=${SITE_ADDRESS}"
        )

    def test_required_env_vars(self) -> None:
        """Test method."""
        assert EnvHostShellConfigFile.I.required_env_vars() == (
            "SITE_ADDRESS",
            "BIND_IP",
        )

    def test_script(self) -> None:
        """Test method."""
        script = EnvHostShellConfigFile.I.script()
        assert "source scripts/host/connect.sh" in script
        assert "umask 077" in script
        assert 'env_dir="$(mktemp --directory)"' in script
        assert "trap 'rm --recursive \"${env_dir}\"' EXIT" in script
        assert "BIND_IP=${BIND_IP}" in script
        assert "SITE_ADDRESS=${SITE_ADDRESS}" in script
        assert "project_sync .env" in script

    def test_stem(self) -> None:
        """Test method."""
        assert EnvHostShellConfigFile.I.stem() == "env"
