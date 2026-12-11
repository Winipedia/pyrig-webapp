"""Test module."""

from pathlib import Path

from pyrig_webapp.rig.configs.host.sync_files import SyncFilesHostShellConfigFile


class TestSyncFilesHostShellConfigFile:
    """Test class."""

    def test_paths_script(self) -> None:
        """Test method."""
        assert (
            SyncFilesHostShellConfigFile.I.paths_script()
            == """paths=(
  caddy
  scripts/compose-up.sh
  compose.yml
  compose-modes/pull.yml
)"""
        )

    def test_paths_var(self) -> None:
        """Test method."""
        assert SyncFilesHostShellConfigFile.I.paths_var() == "paths"

    def test_script(self) -> None:
        """Test method."""
        script = SyncFilesHostShellConfigFile.I.script()
        assert "source scripts/host/connect.sh" in script
        assert "paths=(" in script
        assert 'project_sync "${paths[@]}"' in script

    def test_stem(self) -> None:
        """Test method."""
        assert SyncFilesHostShellConfigFile.I.stem() == "sync-files"

    def test_sync_paths(self) -> None:
        """Test method."""
        assert SyncFilesHostShellConfigFile.I.sync_paths() == (
            Path("caddy"),
            Path("scripts/compose-up.sh"),
            Path("compose.yml"),
            Path("compose-modes/pull.yml"),
        )
