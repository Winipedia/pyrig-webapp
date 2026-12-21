"""Compose configuration management."""

from collections.abc import Callable
from pathlib import Path
from typing import Any, override

from pyrig_containers.rig.configs.containers.compose import (
    ComposeConfigFile as BaseComposeConfigFile,
)

from pyrig_webapp.rig.configs.containers.file import ContainerfileConfigFile
from pyrig_webapp.rig.tools.host import Host
from pyrig_webapp.rig.tools.web_app.framework import WebAppFramework
from pyrig_webapp.rig.tools.web_app.server import WebServer


class ComposeConfigFile(BaseComposeConfigFile):
    """Configure the web app and its public HTTPS reverse proxy."""

    @override
    def named_volumes(self) -> dict[str, Any]:
        """Return the named volumes of the compose configuration."""
        return {
            **super().named_volumes(),
            self.volume_name_web_server_data(): {},
        }

    @override
    def service_app_cpus(self) -> float:
        """Return the CPU limit for Reflex compilation and serving."""
        return 4

    @override
    def service_app_health_check(self) -> dict[str, Any]:
        """Return the base app health check with the Reflex probe."""
        return {
            **super().service_app_health_check(),
            **self.health_check(
                test=(
                    "CMD",
                    *WebAppFramework.I.health_check_args(),
                ),
                start_period="120s",
                start_interval="1s",
            ),
        }

    @override
    def service_app_memory(self) -> str:
        """Return the memory limit for Reflex compilation and serving."""
        return "4G"

    @override
    def service_app_settings(self) -> dict[str, Any]:
        """Add temporary mount paths to the app service settings."""
        return {**super().service_app_settings(), "tmpfs": self.service_app_tmpfs()}

    @override
    def services(self) -> tuple[Callable[[], dict[str, Any]], ...]:
        """Include the web server alongside the application."""
        return (*super().services(), self.service_web_server)

    @override
    def service(
        self,
        *,
        restart: str | None = None,
        **kwargs: Any,
    ) -> dict[str, Any]:
        """Return a service using the web app's default restart policy.

        Args:
            restart: Container restart policy; defaults to `always`.
            **kwargs: Additional settings forwarded to the base service builder.

        Returns:
            The service configuration.
        """
        if restart is None:
            restart = "always"
        return super().service(
            restart=restart,
            **kwargs,
        )

    def service_app_tmpfs(self) -> list[Path]:
        """Return temporary mount paths for the app service."""
        return [
            Path("home") / ContainerfileConfigFile.I.username(),
            Path("tmp"),
            *(
                ContainerfileConfigFile.I.working_dir() / path
                for path in WebAppFramework.I.temporary_project_paths()
            ),
        ]

    def service_web_server(self) -> dict[str, Any]:
        """Return the web server service configuration."""
        return self.service(
            **self.service_web_server_settings(),
        )

    def service_web_server_settings(self) -> dict[str, Any]:
        """Return the settings for the web server service."""
        return {
            "image": WebServer.I.container_image(),
            "pull_policy": self.service_web_server_pull_policy(),
            "environment": self.service_web_server_environment(),
            "ports": self.service_web_server_ports(),
            "volumes": self.service_web_server_volumes(),
            "depends_on": self.service_web_server_depends_on(),
            "health_check": self.service_web_server_health_check(),
            "cap_add": self.service_web_server_cap_add(),
            "cpus": self.service_web_server_cpus(),
            "memory": self.service_web_server_memory(),
        }

    def service_web_server_cap_add(self) -> list[str]:
        """Return capabilities to add to the web server service."""
        return ["NET_BIND_SERVICE"]

    def service_web_server_cpus(self) -> float:
        """Return the CPU limit of the web server service."""
        return 1

    def service_web_server_depends_on(self) -> dict[str, Any]:
        """Return the web server service dependencies."""
        return self.depends_on(service=self.service_app)

    def service_web_server_environment(self) -> dict[str, Any]:
        """Return the web server service environment."""
        name = WebServer.I.env_var_site_address()
        return {name: f"${{{name}:-localhost}}"}

    def service_web_server_health_check(self) -> dict[str, Any]:
        """Return a health check that requests the web server's admin API."""
        return self.health_check(
            test=(
                "CMD",
                *WebServer.I.health_check_args(),
            ),
            start_period="10s",
            start_interval="1s",
        )

    def service_web_server_memory(self) -> str:
        """Return the memory limit of the web server service."""
        return "1G"

    def service_web_server_ports(self) -> list[dict[str, Any]]:
        """Return the web server service published ports."""
        host_ip = f"${{{WebServer.I.env_var_bind_ip()}:-{Host.I.loopback_ip()}}}"
        return [
            self.port(
                WebServer.I.http_container_port(),
                WebServer.I.http_host_port(),
                host_ip=host_ip,
            ),
            self.port(
                WebServer.I.https_container_port(),
                WebServer.I.https_host_port(),
                host_ip=host_ip,
            ),
            self.port(
                WebServer.I.https_container_port(),
                WebServer.I.https_host_port(),
                host_ip=host_ip,
                protocol="udp",
            ),
        ]

    def service_web_server_pull_policy(self) -> str:
        """Return the web server service image pull policy."""
        return "always"

    def service_web_server_volumes(self) -> list[dict[str, Any]]:
        """Return the web server service volume mounts."""
        return [
            self.volume(
                WebServer.I.config_dir(),
                WebServer.I.container_config_dir(),
                type_="bind",
                read_only=True,
            ),
            self.volume(
                Path(self.volume_name_web_server_data()),
                WebServer.I.container_data_dir(),
            ),
        ]

    def volume_name_web_server_data(self) -> str:
        """Return the web server's persistent data volume name."""
        return "web-server-data"
