"""Compose configuration management."""

from collections.abc import Callable
from pathlib import Path
from typing import Any, Literal, override
from urllib import request
from urllib.request import urlopen

from pyrig.core.iterate import sorted_dict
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
    def service_app_settings(self) -> dict[str, Any]:
        """Return the base app service settings with a health check."""
        settings = super().service_app_settings()
        settings["healthcheck"] = self.app_healthcheck()
        return settings

    @override
    def services(self) -> tuple[Callable[[], dict[str, Any]], ...]:
        """Include the web server alongside the application."""
        return (*super().services(), self.service_web_server)

    @override
    def _configs(self) -> dict[str, Any]:
        """Include persistent storage for Caddy's data."""
        return {
            **super()._configs(),
            "volumes": sorted_dict(self.named_volumes()),
        }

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

    def app_healthcheck(self) -> dict[str, Any]:
        """Return a health check that requests the Reflex ping endpoint."""
        url = f"http://localhost:{WebAppFramework.I.frontend_port()}{Endpoint.PING}"
        probe = f"""from {request.__name__} import {urlopen.__name__}
{urlopen.__name__}('{url}')"""
        return {
            "test": [
                "CMD",
                *ProgrammingLanguage.I.args(
                    "-c",
                    probe,
                ),
            ],
        }

    def named_volumes(self) -> dict[str, Any]:
        """Return the named volumes of the compose configuration."""
        return {
            self.volume_name_web_server_data(): {},
        }

    def service_web_server(self) -> dict[str, Any]:
        """Return the web server service configuration."""
        return self.service(
            **self.service_web_server_settings(),
        )

    def service_web_server_settings(self) -> dict[str, Any]:
        """Return the settings for the web server service."""
        return {
            "image": WebServer.I.container_image(),
            "pull_policy": "always",
            "environment": {
                WebServer.I.env_var_site_address(): (
                    f"${{{WebServer.I.env_var_site_address()}:-localhost}}"
                ),
            },
            "ports": [
                f"{WebServer.I.http_host_port()}:{WebServer.I.http_container_port()}",
                f"{WebServer.I.https_host_port()}:{WebServer.I.https_container_port()}",
                (
                    f"{WebServer.I.https_host_port()}:"
                    f"{WebServer.I.https_container_port()}/udp"
                ),
            ],
            "volumes": [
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
            ],
            "healthcheck": self.web_server_healthcheck(),
            "cap_add": ["NET_BIND_SERVICE"],
        }

    def volume(
        self,
        host_path: Path,
        container_path: Path,
        *,
        type_: Literal["volume", "bind"] = "volume",
        read_only: bool = False,
    ) -> dict[str, Any]:
        """Return a Compose long-syntax volume mount.

        Args:
            host_path: Relative host path or named volume identifier.
            container_path: Mount destination relative to the container root.
            type_: Mount type, either `volume` or `bind`; defaults to `volume`.
            read_only: Whether to mount the volume read-only; defaults to `False`.

        Returns:
            A Compose volume mount configuration.

        """
        source = host_path.as_posix()
        if type_ == "bind":
            source = f"./{source}"
        volume = {
            "type": type_,
            "source": source,
            "target": f"/{container_path.as_posix()}",
        }
        if read_only:
            volume["read_only"] = True
        return volume

    def volume_name_web_server_data(self) -> str:
        """Return the web server's persistent data volume name."""
        return "web-server-data"

    def web_server_healthcheck(self) -> dict[str, Any]:
        """Return a health check that requests the web server's admin API."""
        return {
            "test": [
                "CMD",
                *Host.I.http_client_args(WebServer.I.healthcheck_url(), fail=True),
            ],
        }
