"""Compose configuration management."""

from collections.abc import Callable
from pathlib import Path
from typing import Any, override
from urllib import request
from urllib.request import urlopen

from pyrig.rig.tools.programming_language import ProgrammingLanguage
from pyrig_containers.rig.configs.containers.compose import (
    ComposeConfigFile as BaseComposeConfigFile,
)
from reflex.constants import Endpoint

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
    def service_app_healthcheck(self) -> dict[str, Any]:
        """Return the base app health check with the Reflex probe."""
        url = f"http://localhost:{WebAppFramework.I.frontend_port()}{Endpoint.PING}"
        probe = f"""from {request.__name__} import {urlopen.__name__}
{urlopen.__name__}('{url}')"""
        return {
            **super().service_app_healthcheck(),
            "test": [
                "CMD",
                *ProgrammingLanguage.I.args(
                    "-c",
                    probe,
                ),
            ],
        }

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

    def service_web_server(self) -> dict[str, Any]:
        """Return the web server service configuration."""
        return self.service(
            **self.service_web_server_settings(),
        )

    def service_web_server_settings(self) -> dict[str, Any]:
        """Return the settings for the web server service."""
        return {
            "image": self.service_web_server_image(),
            "pull_policy": self.service_web_server_pull_policy(),
            "environment": self.service_web_server_environment(),
            "ports": self.service_web_server_ports(),
            "volumes": self.service_web_server_volumes(),
            "depends_on": self.service_web_server_depends_on(),
            "healthcheck": self.service_web_server_healthcheck(),
            "cap_add": self.service_web_server_cap_add(),
        }

    def service_web_server_cap_add(self) -> list[str]:
        """Return capabilities to add to the web server service."""
        return ["NET_BIND_SERVICE"]

    def service_web_server_depends_on(self) -> dict[str, Any]:
        """Return the web server service dependencies."""
        return {}

    def service_web_server_environment(self) -> dict[str, Any]:
        """Return the web server service environment."""
        name = WebServer.I.env_var_site_address()
        return {name: f"${{{name}:-localhost}}"}

    def service_web_server_healthcheck(self) -> dict[str, Any]:
        """Return a health check that requests the web server's admin API."""
        return {
            "test": [
                "CMD",
                *Host.I.http_client_args(WebServer.I.healthcheck_url(), fail=True),
            ],
        }

    def service_web_server_image(self) -> str:
        """Return the web server service image."""
        return WebServer.I.container_image()

    def service_web_server_ports(self) -> list[dict[str, Any]]:
        """Return the web server service published ports."""
        return [
            self.port(
                WebServer.I.http_container_port(),
                WebServer.I.http_host_port(),
            ),
            self.port(
                WebServer.I.https_container_port(),
                WebServer.I.https_host_port(),
            ),
            self.port(
                WebServer.I.https_container_port(),
                WebServer.I.https_host_port(),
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
