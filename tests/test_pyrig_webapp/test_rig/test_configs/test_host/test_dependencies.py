"""Test module."""

from pyrig_webapp.rig.configs.host.dependencies import DependenciesHostShellConfigFile


class TestDependenciesHostShellConfigFile:
    """Test class."""

    def test_python_dependencies_script(self) -> None:
        """Test method."""
        script = DependenciesHostShellConfigFile.I.python_dependencies_script()
        assert "https://astral.sh/uv/install.sh | sh" in script
        assert 'export PATH="${HOME}/.local/bin:${PATH}"' in script
        assert "uv tool upgrade --all" in script
        assert "uv tool install podman-compose" in script

    def test_script(self) -> None:
        """Test method."""
        script = DependenciesHostShellConfigFile.I.script()
        assert "sudo apt-get update" in script
        assert "uv tool install podman-compose" in script

    def test_stem(self) -> None:
        """Test method."""
        assert DependenciesHostShellConfigFile.I.stem() == "dependencies"

    def test_system_dependencies_script(self) -> None:
        """Test method."""
        script = DependenciesHostShellConfigFile.I.system_dependencies_script()
        assert "sudo apt-get update" in script
        assert "sudo apt-get upgrade --yes" in script
        assert "sudo apt-get autoremove --purge --yes" in script
        assert "sudo apt-get install --yes podman" in script
