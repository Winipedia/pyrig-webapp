"""Test module."""

from pyrig_webapp.rig.configs.version_control.remote.workflows.host import (
    HostWorkflowConfigFile,
)


class TestHostWorkflowConfigFile:
    """Test class."""

    def test_env_file_env(self) -> None:
        """Test method."""
        assert HostWorkflowConfigFile.I.env_file_env() == {
            "BIND_IP": "${{ secrets.BIND_IP }}",
            "SITE_ADDRESS": "${{ secrets.SITE_ADDRESS }}",
        }

    def test_insert_remote_shell_host(self) -> None:
        """Test method."""
        assert (
            HostWorkflowConfigFile.I.insert_remote_shell_host()
            == "${{ secrets.SSH_HOST }}"
        )

    def test_insert_remote_shell_private_key(self) -> None:
        """Test method."""
        assert HostWorkflowConfigFile.I.insert_remote_shell_private_key() == (
            "${{ secrets.SSH_PRIVATE_KEY }}"
        )

    def test_insert_remote_shell_private_key_expansion(self) -> None:
        """Test method."""
        assert HostWorkflowConfigFile.I.insert_remote_shell_private_key_expansion() == (
            '"${SSH_PRIVATE_KEY}"'
        )

    def test_insert_remote_shell_user(self) -> None:
        """Test method."""
        assert (
            HostWorkflowConfigFile.I.insert_remote_shell_user()
            == "${{ secrets.SSH_USER }}"
        )

    def test_insert_runner_temp(self) -> None:
        """Test method."""
        assert HostWorkflowConfigFile.I.insert_runner_temp() == "${{ runner.temp }}"

    def test_insert_runner_temp_expansion(self) -> None:
        """Test method."""
        assert (
            HostWorkflowConfigFile.I.insert_runner_temp_expansion()
            == '"${RUNNER_TEMP}"'
        )

    def test_job_configure(self) -> None:
        """Test method."""
        workflow = HostWorkflowConfigFile.I
        job = workflow.job_configure()
        assert "configure" in workflow.job_as_dict(workflow.job_configure)
        assert job["environment"] == "host"
        assert job["timeout-minutes"] == 30  # noqa: PLR2004
        assert [step["id"] for step in job["steps"]] == [
            "checkout-repository",
            "create-private-key-file",
            "configure-host",
        ]

    def test_jobs(self) -> None:
        """Test method."""
        workflow = HostWorkflowConfigFile.I
        assert workflow.jobs() == (workflow.job_configure,)

    def test_permissions_job_configure(self) -> None:
        """Test method."""
        assert HostWorkflowConfigFile.I.permissions_job_configure() == {
            "contents": "read",
        }

    def test_remote_shell_env(self) -> None:
        """Test method."""
        assert HostWorkflowConfigFile.I.remote_shell_env() == {
            "SSH_HOST": "${{ secrets.SSH_HOST }}",
            "SSH_USER": "${{ secrets.SSH_USER }}",
            "SSH_PRIVATE_KEY": "${{ runner.temp }}/ssh-private-key",
        }

    def test_remote_shell_private_key_filename(self) -> None:
        """Test method."""
        assert (
            HostWorkflowConfigFile.I.remote_shell_private_key_filename()
            == "ssh-private-key"
        )

    def test_remote_shell_private_key_path(self) -> None:
        """Test method."""
        assert HostWorkflowConfigFile.I.remote_shell_private_key_path() == (
            "${{ runner.temp }}/ssh-private-key"
        )

    def test_stem(self) -> None:
        """Test method."""
        assert HostWorkflowConfigFile.I.stem() == "host"

    def test_step_configure_host(self) -> None:
        """Test method."""
        step = HostWorkflowConfigFile.I.step_configure_host()
        assert step["run"] == "bash scripts/host/configure.sh"
        assert step["env"]["BIND_IP"] == "${{ secrets.BIND_IP }}"
        assert step["env"]["SITE_ADDRESS"] == "${{ secrets.SITE_ADDRESS }}"
        assert step["env"]["SSH_HOST"] == "${{ secrets.SSH_HOST }}"

    def test_step_create_private_key_file(self) -> None:
        """Test method."""
        step = HostWorkflowConfigFile.I.step_create_private_key_file()
        assert 'cd "${RUNNER_TEMP}"' in step["run"]
        assert r"""printf '%s\n' "${SSH_PRIVATE_KEY}" >ssh-private-key""" in step["run"]
        assert "chmod 600 ssh-private-key" in step["run"]
        assert step["env"] == {
            "SSH_PRIVATE_KEY": "${{ secrets.SSH_PRIVATE_KEY }}",
        }

    def test_steps_configure(self) -> None:
        """Test method."""
        workflow = HostWorkflowConfigFile.I
        assert workflow.steps_configure() == (
            workflow.step_checkout_repository,
            workflow.step_create_private_key_file,
            workflow.step_configure_host,
        )

    def test_workflow_triggers(self) -> None:
        """Test method."""
        assert HostWorkflowConfigFile.I.workflow_triggers() == {
            "workflow_call": {
                "secrets": {
                    "BIND_IP": {"required": True},
                    "SITE_ADDRESS": {"required": True},
                    "SSH_HOST": {"required": True},
                    "SSH_PRIVATE_KEY": {"required": True},
                    "SSH_USER": {"required": True},
                },
            },
        }
