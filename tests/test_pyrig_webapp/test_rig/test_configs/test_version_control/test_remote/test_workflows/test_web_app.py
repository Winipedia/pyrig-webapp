"""Test module."""

from pyrig_webapp.rig.configs.version_control.remote.workflows.host import (
    HostWorkflowConfigFile,
)
from pyrig_webapp.rig.configs.version_control.remote.workflows.web_app import (
    WebAppWorkflowConfigFile,
)


class TestWebAppWorkflowConfigFile:
    """Test class."""

    def test_job_deploy(self) -> None:
        """Test method."""
        workflow = WebAppWorkflowConfigFile.I
        job = workflow.job_deploy()
        assert "deploy" in workflow.job_as_dict(workflow.job_deploy)
        assert job["environment"] == "web-app"
        assert [step["id"] for step in job["steps"]] == [
            "checkout-repository",
            "create-remote-shell-configuration-files",
            "deploy-web-app",
        ]

    def test_jobs(self) -> None:
        """Test method."""
        workflow = WebAppWorkflowConfigFile.I
        assert workflow.jobs() == (workflow.job_deploy,)

    def test_permissions_job_deploy(self) -> None:
        """Test method."""
        assert WebAppWorkflowConfigFile.I.permissions_job_deploy() == {
            "contents": "read",
            "packages": "read",
        }

    def test_stem(self) -> None:
        """Test method."""
        assert WebAppWorkflowConfigFile.I.stem() == "web-app"

    def test_step_deploy_web_app(self) -> None:
        """Test method."""
        step = WebAppWorkflowConfigFile.I.step_deploy_web_app()
        assert step["run"] == "bash scripts/host/deploy.sh"
        assert step["env"]["USERNAME"] == "${{ github.actor }}"
        assert step["env"]["PASSWORD"] == "${{ secrets.GITHUB_TOKEN }}"  # noqa: S105
        assert step["env"]["SSH_HOST"] == "${{ secrets.SSH_HOST }}"

    def test_steps_deploy(self) -> None:
        """Test method."""
        workflow = WebAppWorkflowConfigFile.I
        assert workflow.steps_deploy() == (
            workflow.step_checkout_repository,
            HostWorkflowConfigFile.I.step_create_remote_shell_configuration_files,
            workflow.step_deploy_web_app,
        )

    def test_workflow_triggers(self) -> None:
        """Test method."""
        assert WebAppWorkflowConfigFile.I.workflow_triggers() == {
            "workflow_call": {
                "secrets": {
                    "SSH_HOST": {"required": True},
                    "SSH_KNOWN_HOSTS": {"required": True},
                    "SSH_PRIVATE_KEY": {"required": True},
                    "SSH_USER": {"required": True},
                },
            },
        }
