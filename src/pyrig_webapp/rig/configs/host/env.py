"""Generate the project environment synchronization script."""

from typing import override

from pyrig_env.rig.configs.env import EnvConfigFile

from pyrig_webapp.rig.configs.base.host_shell import HostShellConfigFile
from pyrig_webapp.rig.configs.host.connect import ConnectHostShellConfigFile
from pyrig_webapp.rig.tools.host import Host
from pyrig_webapp.rig.tools.web_app.server import WebServer


class EnvHostShellConfigFile(HostShellConfigFile):
    """Generate a script that syncs the project's Compose environment."""

    @override
    def required_env_vars(self) -> tuple[str, ...]:
        """Return the variables to sync to the project environment."""
        return (
            *super().required_env_vars(),
            WebServer.I.env_var_site_address(),
            WebServer.I.env_var_bind_ip(),
        )

    @override
    def script(self) -> str:
        """Return commands to create a temporary environment file and sync it."""
        env_path = EnvConfigFile.I.path().as_posix()
        remove_env_dir = Host.I.remove_files_args('"${env_dir}"', recursive=True)
        sync_args = ConnectHostShellConfigFile.I.project_sync_args(env_path)
        env_dir_var = "env_dir"
        return f"""source {ConnectHostShellConfigFile.I.path().as_posix()}

{Host.I.set_file_creation_mask_args("077")}
{env_dir_var}="$({Host.I.make_temp_args(directory=True)})"
{Host.I.set_shell_handler_args(f"'{remove_env_dir}'", "EXIT")}
{Host.I.file_reader_args()} >"${{{env_dir_var}}}/{env_path}" <<EOF
{self.env_file_content()}
EOF

(
  {Host.I.change_directory_args(f'"${{{env_dir_var}}}"')}
  {sync_args}
)
"""

    @override
    def stem(self) -> str:
        """Return the environment script filename stem."""
        return "env"

    def env_file_content(self) -> str:
        """Return the content of the environment file."""
        return "\n".join(
            f"{name}=${{{name}}}" for name in self.required_env_vars_sorted()
        )
