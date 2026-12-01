"""Extend deployment with the reusable web app workflow."""

from collections.abc import Callable
from typing import Any, override

from pyrig_containers.rig.configs.version_control.remote.workflows.deploy import (
    DeployWorkflowConfigFile as BaseDeployWorkflowConfigFile,
)

from pyrig_webapp.rig.configs.version_control.remote.workflows.host import (
    HostWorkflowConfigFile,
)
from pyrig_webapp.rig.configs.version_control.remote.workflows.web_app import (
    WebAppWorkflowConfigFile,
)


class DeployWorkflowConfigFile(BaseDeployWorkflowConfigFile):
    """Add host configuration and web app deployment to the deployment workflow."""

    @override
    def jobs(self) -> tuple[Callable[[], dict[str, Any]], ...]:
        """Return the base job builders and the host and web app job builders."""
        return (*super().jobs(), self.job_host, self.job_web_app)

    def job_web_app(self) -> dict[str, Any]:
        """Return a call to the web app workflow after image and host jobs."""
        return self.job_workflow_call(
            workflow=WebAppWorkflowConfigFile,
            needs=self.job_web_app_needs(),
        )

    def job_web_app_needs(self) -> tuple[Callable[[], dict[str, Any]], ...]:
        """Return the container image and host job builders as prerequisites."""
        return (self.job_container_image, self.job_host)

    def job_host(self) -> dict[str, Any]:
        """Return a call to the reusable host workflow."""
        return self.job_workflow_call(
            workflow=HostWorkflowConfigFile,
        )
