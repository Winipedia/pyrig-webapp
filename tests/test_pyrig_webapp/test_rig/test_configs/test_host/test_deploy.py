"""Test module."""

from pyrig_webapp.rig.configs.host.deploy import DeployHostShellConfigFile


class TestDeployHostShellConfigFile:
    """Test class."""

    def test_env_var_password(self) -> None:
        """Test method."""
        assert DeployHostShellConfigFile.I.env_var_password() == "PASSWORD"

    def test_env_var_username(self) -> None:
        """Test method."""
        assert DeployHostShellConfigFile.I.env_var_username() == "USERNAME"

    def test_required_env_vars(self) -> None:
        """Test method."""
        assert DeployHostShellConfigFile.I.required_env_vars() == (
            "USERNAME",
            "PASSWORD",
        )

    def test_script(self) -> None:
        """Test method."""
        script = DeployHostShellConfigFile.I.script()
        assert "source scripts/host/connect.sh" in script
        assert "podman login ghcr.io" in script
        assert "--password-stdin" in script
        assert 'project_run "bash scripts/compose-up.sh pull"' in script

    def test_stem(self) -> None:
        """Test method."""
        assert DeployHostShellConfigFile.I.stem() == "deploy"
