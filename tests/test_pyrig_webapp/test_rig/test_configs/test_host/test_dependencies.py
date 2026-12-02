"""Test module."""

from pyrig_webapp.rig.configs.host.dependencies import DependenciesHostShellConfigFile


class TestDependenciesHostShellConfigFile:
    """Test class."""

    def test_python_dependencies_script(self) -> None:
        """Test method."""
        assert (
            DependenciesHostShellConfigFile.I.python_dependencies_script()
            == r"""sudo pipx upgrade-all --global
sudo \
  pipx \
  install \
  --global \
  podman-compose"""
        )

    def test_script(self) -> None:
        """Test method."""
        script = DependenciesHostShellConfigFile.I.script()
        assert "sudo apt-get update" in script
        assert "  podman-compose" in script

    def test_stem(self) -> None:
        """Test method."""
        assert DependenciesHostShellConfigFile.I.stem() == "dependencies"

    def test_system_dependencies_script(self) -> None:
        """Test method."""
        assert DependenciesHostShellConfigFile.I.system_dependencies_script() == (
            r"""sudo apt-get update
sudo apt-get upgrade --yes
sudo apt-get autoremove --purge --yes
sudo \
  apt-get \
  install \
  --yes \
  curl \
  iptables \
  nftables \
  pipx \
  podman \
  rsync \
  systemd"""
        )
