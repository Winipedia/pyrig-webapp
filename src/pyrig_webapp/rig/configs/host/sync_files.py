"""Generate the host project file synchronization script."""

from pathlib import Path
from typing import override

from pyrig_containers.rig.configs.containers.compose import (
    ComposeConfigFile,
    ComposePullConfigFile,
)
from pyrig_containers.rig.configs.containers.compose_up import ComposeUpConfigFile

from pyrig_webapp.rig.configs.base.host_shell import HostShellConfigFile
from pyrig_webapp.rig.configs.host.connect import ConnectHostShellConfigFile
from pyrig_webapp.rig.tools.web_app.server import WebServer


class SyncFilesHostShellConfigFile(HostShellConfigFile):
    """Generate a script to sync deployment files to the remote project directory."""

    @override
    def script(self) -> str:
        """Return the shell array and command used to sync deployment files."""
        return f"""source {ConnectHostShellConfigFile.I.path().as_posix()}

{self.paths_script()}

{ConnectHostShellConfigFile.I.project_sync_args(f'"${{{self.paths_var()}[@]}}"')}
"""

    @override
    def stem(self) -> str:
        """Return the synchronization script filename stem."""
        return "sync-files"

    def paths_script(self) -> str:
        """Return the shell array of project files to synchronize."""
        paths = "\n".join(f"  {path.as_posix()}" for path in self.sync_paths())
        return f"""{self.paths_var()}=(
{paths}
)"""

    def paths_var(self) -> str:
        """Return the synchronization paths shell variable name."""
        return "paths"

    def sync_paths(self) -> tuple[Path, ...]:
        """Return the project files and directories to synchronize."""
        return (
            WebServer.I.config_dir(),
            ComposeUpConfigFile.I.path(),
            ComposeConfigFile.I.path(),
            ComposePullConfigFile.I.path(),
        )
