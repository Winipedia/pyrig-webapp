"""Reusable workflow for configuring a deployment host."""

from collections.abc import Callable
from typing import Any, override

from pyrig.rig.configs.base.workflow import WorkflowConfigFile
from pyrig.rig.tools.linting.shell import ShellLinter

from pyrig_webapp.rig.configs.host.configure import ConfigureHostShellConfigFile
from pyrig_webapp.rig.configs.host.connect import ConnectHostShellConfigFile
from pyrig_webapp.rig.configs.host.env import EnvHostShellConfigFile
from pyrig_webapp.rig.tools.host import Host


class HostWorkflowConfigFile(WorkflowConfigFile):
    """Reusable workflow for configuring a deployment host."""

    @override
    def jobs(self) -> tuple[Callable[[], dict[str, Any]], ...]:
        """Return the host configuration job builder."""
        return (self.job_configure,)

    @override
    def workflow_triggers(self) -> dict[str, Any]:
        """Return a reusable-workflow trigger."""
        return self.on_workflow_call()

    @override
    def stem(self) -> str:
        """Return the workflow file stem, `host`."""
        return "host"

    def job_configure(self) -> dict[str, Any]:
        """Return the host configuration job."""
        return self.job(
            environment=self.stem(),
            timeout_minutes=30,
            permissions=self.permissions_job_configure(),
            steps=self.steps_configure(),
        )

    def permissions_job_configure(self) -> dict[str, str]:
        """Return read-only repository permissions for checkout."""
        return self.permission_contents()

    def steps_configure(self) -> tuple[Callable[[], dict[str, Any]], ...]:
        """Return builders for checkout, SSH setup, and host configuration steps."""
        return (
            self.step_checkout_repository,
            self.step_create_remote_shell_configuration_files,
            self.step_configure_host,
        )

    def step_configure_host(self) -> dict[str, Any]:
        """Return a step that runs the host configuration script."""
        return self.step(
            run=str(
                ShellLinter.I.run_script_args(
                    file=ConfigureHostShellConfigFile.I.path(),
                ),
            ),
            env={
                **self.remote_shell_env(),
                **self.env_file_env(),
            },
        )

    def step_create_remote_shell_configuration_files(self) -> dict[str, Any]:
        """Return a step that writes SSH key and known hosts files from secrets."""
        private_key_var = ConnectHostShellConfigFile.I.env_var_private_key()
        known_hosts_var = ConnectHostShellConfigFile.I.env_var_known_hosts()

        known_hosts_expansion = self.insert_remote_shell_known_hosts_expansion()
        private_key_expansion = self.insert_remote_shell_private_key_expansion()
        private_key_filename = self.remote_shell_private_key_filename()
        known_hosts_filename = self.remote_shell_known_hosts_filename()
        return self.step(
            run=f"""\
{Host.I.change_directory_args(self.insert_runner_temp_expansion())}
printf '%s\\n' {private_key_expansion} >{private_key_filename}
printf '%s\\n' {known_hosts_expansion} >{known_hosts_filename}
chmod 600 {private_key_filename} {known_hosts_filename}""",
            env={
                private_key_var: self.insert_remote_shell_private_key(),
                known_hosts_var: self.insert_remote_shell_known_hosts(),
            },
        )

    def env_file_env(self) -> dict[str, str]:
        """Return secret expressions for the project environment variables."""
        return {
            name: self.insert_expression(self.secrets_var(name))
            for name in EnvHostShellConfigFile.I.required_env_vars()
        }

    def insert_remote_shell_known_hosts(self) -> str:
        """Return the SSH known hosts secret expression."""
        return self.insert_expression(
            self.secrets_var(ConnectHostShellConfigFile.I.env_var_known_hosts()),
        )

    def insert_remote_shell_known_hosts_expansion(self) -> str:
        """Return the SSH known hosts shell expansion."""
        return self.insert_parameter_expansion(
            ConnectHostShellConfigFile.I.env_var_known_hosts(),
        )

    def insert_remote_shell_private_key(self) -> str:
        """Return the SSH private key secret expression."""
        return self.insert_expression(
            self.secrets_var(ConnectHostShellConfigFile.I.env_var_private_key()),
        )

    def insert_remote_shell_private_key_expansion(self) -> str:
        """Return the SSH private key shell expansion."""
        return self.insert_parameter_expansion(
            ConnectHostShellConfigFile.I.env_var_private_key(),
        )

    def insert_runner_temp_expansion(self) -> str:
        """Return the runner temporary directory shell expansion."""
        return self.insert_parameter_expansion("RUNNER_TEMP")

    def remote_shell_env(self) -> dict[str, str]:
        """Return the SSH connection environment."""
        return {
            ConnectHostShellConfigFile.I.env_var_host(): (
                self.insert_remote_shell_host()
            ),
            ConnectHostShellConfigFile.I.env_var_user(): (
                self.insert_remote_shell_user()
            ),
            ConnectHostShellConfigFile.I.env_var_private_key(): (
                self.remote_shell_private_key_path()
            ),
            ConnectHostShellConfigFile.I.env_var_known_hosts(): (
                self.remote_shell_known_hosts_path()
            ),
        }

    def insert_remote_shell_host(self) -> str:
        """Return the SSH host secret expression."""
        return self.insert_expression(
            self.secrets_var(ConnectHostShellConfigFile.I.env_var_host()),
        )

    def insert_remote_shell_user(self) -> str:
        """Return the SSH user secret expression."""
        return self.insert_expression(
            self.secrets_var(ConnectHostShellConfigFile.I.env_var_user()),
        )

    def remote_shell_known_hosts_path(self) -> str:
        """Return the runner's SSH known hosts file path."""
        return f"{self.insert_runner_temp()}/{self.remote_shell_known_hosts_filename()}"

    def remote_shell_private_key_path(self) -> str:
        """Return the runner's SSH private key file path."""
        return f"{self.insert_runner_temp()}/{self.remote_shell_private_key_filename()}"

    def insert_runner_temp(self) -> str:
        """Return the runner temporary directory expression."""
        return self.insert_expression("runner.temp")

    def remote_shell_known_hosts_filename(self) -> str:
        """Return the SSH known hosts filename."""
        return "known-hosts"

    def remote_shell_private_key_filename(self) -> str:
        """Return the SSH private key filename."""
        return "ssh-private-key"
