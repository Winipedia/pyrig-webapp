"""Generate the remote web app deployment script."""

from typing import override

from pyrig.rig.tools.linting.shell import ShellLinter
from pyrig_containers.rig.configs.containers.compose import ComposePullConfigFile
from pyrig_containers.rig.configs.containers.compose_up import ComposeUpConfigFile
from pyrig_containers.rig.tools.containers.engine import ContainerEngine
from pyrig_containers.rig.tools.containers.registry import ContainerRegistry

from pyrig_webapp.rig.configs.base.host_shell import HostShellConfigFile
from pyrig_webapp.rig.configs.host.connect import ConnectHostShellConfigFile


class DeployHostShellConfigFile(HostShellConfigFile):
    """Generate a script to deploy the web app on the remote host."""

    @override
    def required_env_vars(self) -> tuple[str, ...]:
        """Return the registry credentials required for deployment."""
        return (
            *super().required_env_vars(),
            self.env_var_username(),
            self.env_var_password(),
        )

    @override
    def script(self) -> str:
        """Return commands to log in to the registry and deploy in pull mode."""
        login = ContainerEngine.I.login_pipe_stdin_args(
            registry=ContainerRegistry.I.host(),
            username=f"""$(printf '%q' "${{{self.env_var_username()}}}")""",
            password=f"""$(printf '%q' "${{{self.env_var_password()}}}")""",
        )
        login_args = ConnectHostShellConfigFile.I.run_args(f'"{login}"')
        compose = ShellLinter.I.run_script_args(
            ComposePullConfigFile.I.mode(),
            file=ComposeUpConfigFile.I.path(),
        )
        deploy = ConnectHostShellConfigFile.I.project_run_args(f'"{compose}"')
        return f"""source {ConnectHostShellConfigFile.I.path().as_posix()}

{login_args}

{deploy}
"""

    @override
    def stem(self) -> str:
        """Return the deployment script filename stem."""
        return "deploy"

    def env_var_password(self) -> str:
        """Return the registry password environment variable name."""
        return "PASSWORD"

    def env_var_username(self) -> str:
        """Return the registry username environment variable name."""
        return "USERNAME"
