"""Reusable workflow for deploying a web app."""

from collections.abc import Callable
from typing import Any, override

from pyrig.rig.configs.base.workflow import WorkflowConfigFile
from pyrig.rig.tools.linting.shell import ShellLinter
from pyrig_containers.rig.configs.version_control.remote.workflows.container_image import (  # noqa: E501
    ContainerImageWorkflowConfigFile,
)

from pyrig_webapp.rig.configs.host.deploy import DeployHostShellConfigFile
from pyrig_webapp.rig.configs.version_control.remote.workflows.host import (
    HostWorkflowConfigFile,
)


class WebAppWorkflowConfigFile(WorkflowConfigFile):
    """Define a reusable workflow to deploy the web app."""

    @override
    def jobs(self) -> tuple[Callable[[], dict[str, Any]], ...]:
        """Return the deployment job builder."""
        return (self.job_deploy,)

    @override
    def workflow_triggers(self) -> dict[str, Any]:
        """Return a reusable-workflow trigger."""
        return self.on_workflow_call()

    @override
    def stem(self) -> str:
        """Return the workflow file stem, `web-app`."""
        return "web-app"

    def job_deploy(self) -> dict[str, Any]:
        """Return the web app deployment job."""
        return self.job(
            environment=self.stem(),
            timeout_minutes=60,
            permissions=self.permissions_job_deploy(),
            steps=self.steps_deploy(),
        )

    def permissions_job_deploy(self) -> dict[str, str]:
        """Return read access for checkout and the container registry."""
        return {**self.permission_contents(), **self.permission("packages")}

    def steps_deploy(self) -> tuple[Callable[[], dict[str, Any]], ...]:
        """Return builders for checkout, SSH setup, and deployment steps."""
        return (
            self.step_checkout_repository,
            HostWorkflowConfigFile.I.step_create_remote_shell_configuration_files,
            self.step_deploy_web_app,
        )

    def step_deploy_web_app(self) -> dict[str, Any]:
        """Return a step that runs the remote pull deployment script."""
        return self.step(
            run=str(
                ShellLinter.I.run_script_args(file=DeployHostShellConfigFile.I.path()),
            ),
            env={
                **HostWorkflowConfigFile.I.remote_shell_env(),
                DeployHostShellConfigFile.I.env_var_username(): (
                    ContainerImageWorkflowConfigFile.I.insert_actor()
                ),
                DeployHostShellConfigFile.I.env_var_password(): (
                    self.insert_github_token()
                ),
            },
        )
