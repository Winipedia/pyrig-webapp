"""Test module."""

from pyrig_webapp.rig.configs.version_control.remote.workflows.deploy import (
    DeployWorkflowConfigFile,
)


class TestDeployWorkflowConfigFile:
    """Test class."""

    def test_job_host(self) -> None:
        """Test method."""
        workflow = DeployWorkflowConfigFile.I
        job = workflow.job_as_dict(workflow.job_host)["host"]
        assert job["uses"] == "$/.github/workflows/host.yml"
        assert job["secrets"] == {
            "SITE_ADDRESS": "${{ secrets.SITE_ADDRESS }}",
            "SSH_HOST": "${{ secrets.SSH_HOST }}",
            "SSH_KNOWN_HOSTS": "${{ secrets.SSH_KNOWN_HOSTS }}",
            "SSH_PRIVATE_KEY": "${{ secrets.SSH_PRIVATE_KEY }}",
            "SSH_USER": "${{ secrets.SSH_USER }}",
        }

    def test_job_web_app(self) -> None:
        """Test method."""
        workflow = DeployWorkflowConfigFile.I
        job = workflow.job_as_dict(workflow.job_web_app)["web-app"]
        assert job["uses"] == "$/.github/workflows/web-app.yml"
        assert job["needs"] == ["container-image", "host"]

    def test_job_web_app_needs(self) -> None:
        """Test method."""
        workflow = DeployWorkflowConfigFile.I
        assert workflow.job_web_app_needs() == (
            workflow.job_container_image,
            workflow.job_host,
        )

    def test_jobs(self) -> None:
        """Test method."""
        workflow = DeployWorkflowConfigFile.I
        assert workflow.job_host in workflow.jobs()
        assert workflow.job_web_app in workflow.jobs()
