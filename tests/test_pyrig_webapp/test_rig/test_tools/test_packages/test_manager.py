"""Test module."""

from pyrig_webapp.rig.tools.packages.manager import PackageManager


class TestPackageManager:
    """Test class."""

    def test_install_script_args(self) -> None:
        """Test method."""
        assert tuple(PackageManager.I.install_script_args()) == (
            "curl",
            "--location",
            "--silent",
            "--show-error",
            "--fail",
            "https://astral.sh/uv/install.sh",
        )

    def test_install_script_url(self) -> None:
        """Test method."""
        assert (
            PackageManager.I.install_script_url() == "https://astral.sh/uv/install.sh"
        )

    def test_install_system_tools_args(self) -> None:
        """Test method."""
        assert tuple(map(tuple, PackageManager.I.install_system_tools_args())) == (
            ("uv", "tool", "install", "podman-compose"),
        )

    def test_system_tools(self) -> None:
        """Test method."""
        assert PackageManager.I.system_tools() == ("podman-compose",)

    def test_tool_args(self) -> None:
        """Test method."""
        assert tuple(PackageManager.I.tool_args("list")) == ("uv", "tool", "list")

    def test_tool_install_args(self) -> None:
        """Test method."""
        assert tuple(PackageManager.I.tool_install_args("example")) == (
            "uv",
            "tool",
            "install",
            "example",
        )

    def test_tool_upgrade_args(self) -> None:
        """Test method."""
        assert tuple(PackageManager.I.tool_upgrade_args(all_=True)) == (
            "uv",
            "tool",
            "upgrade",
            "--all",
        )
