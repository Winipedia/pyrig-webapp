"""Test module."""

from pathlib import Path
from typing import Any, override
from unittest.mock import patch

from pyrig_containers.rig.configs.containers.compose import (
    ComposeConfigFile as BaseComposeConfigFile,
)

from pyrig_webapp.rig.configs.containers.compose import ComposeConfigFile
from pyrig_webapp.rig.tools.web_app.framework import WebAppFramework
from pyrig_webapp.rig.tools.web_app.server import WebServer


class TestComposeConfigFile:
    """Test class."""

    def test__configs(self) -> None:
        """Test method."""
        assert ComposeConfigFile.I._configs() == {  # noqa: SLF001
            "name": ComposeConfigFile.I.name(),
            "services": ComposeConfigFile.I.services_configs(),
            "volumes": ComposeConfigFile.I.named_volumes(),
        }

    def test_health_check_commands_use_tool_hooks(self) -> None:
        """Test method."""
        with patch.object(
            WebAppFramework.I,
            "health_check_args",
            return_value=("app-probe",),
        ):
            assert ComposeConfigFile.I.service_app_health_check()["test"] == [
                "CMD",
                "app-probe",
            ]
        with patch.object(
            WebServer.I,
            "health_check_args",
            return_value=("caddy-probe",),
        ):
            assert ComposeConfigFile.I.service_web_server_health_check()["test"] == [
                "CMD",
                "caddy-probe",
            ]

    def test_named_volumes(self) -> None:
        """Test method."""
        assert ComposeConfigFile.I.named_volumes() == {
            "web-server-data": {},
        }

    def test_service(self) -> None:
        """Test method."""
        assert ComposeConfigFile.I.service(
            environment={"MODE": "production"},
        ) == {
            "environment": {"MODE": "production"},
            "restart": "always",
            "deploy": {
                "resources": {
                    "limits": {
                        "cpus": "0.5",
                        "memory": "512M",
                    },
                },
            },
            "read_only": True,
            "cap_drop": ["ALL"],
            "security_opt": ["no-new-privileges:true"],
        }
        assert (
            ComposeConfigFile.I.service(
                restart="always",
            )["restart"]
            == "always"
        )

    def test_service_app(self) -> None:
        """Test method."""
        assert ComposeConfigFile.I.service_app()["tmpfs"] == [
            "/home/appuser:U,mode=700",
            "/tmp:U,mode=700",  # noqa: S108
            "/pyrig-webapp/.states:U,mode=700",
            "/pyrig-webapp/.web:U,mode=700",
            "/pyrig-webapp/assets/external:U,mode=700",
            "/pyrig-webapp/reflex.lock:U,mode=700",
            "/pyrig-webapp/uploaded_files:U,mode=700",
        ]

    def test_service_app_cpus(self) -> None:
        """Test method."""
        assert ComposeConfigFile.I.service_app_cpus() == 4  # noqa: PLR2004

    def test_service_app_health_check(self) -> None:
        """Test method."""
        assert ComposeConfigFile.I.service_app_health_check() == {
            "test": [
                "CMD",
                "python",
                "-c",
                """from urllib.request import urlopen
urlopen('http://localhost:3000/_health')""",
            ],
            "start_period": "120s",
            "start_interval": "1s",
        }

    def test_service_app_health_check_extends_base(self) -> None:
        """Test method."""
        with patch.object(
            BaseComposeConfigFile,
            "service_app_health_check",
            return_value={"interval": "30s"},
        ):
            assert ComposeConfigFile.I.service_app_health_check() == {
                "interval": "30s",
                "test": [
                    "CMD",
                    "python",
                    "-c",
                    """from urllib.request import urlopen
urlopen('http://localhost:3000/_health')""",
                ],
                "start_period": "120s",
                "start_interval": "1s",
            }

    def test_service_app_memory(self) -> None:
        """Test method."""
        assert ComposeConfigFile.I.service_app_memory() == "4G"

    def test_service_app_settings(self) -> None:
        """Test method."""
        assert "health_check" in ComposeConfigFile.I.service_app_settings()
        assert (
            ComposeConfigFile.I.service_app_settings()["tmpfs"]
            == ComposeConfigFile.I.service_app_tmpfs()
        )

    def test_service_app_tmpfs(self) -> None:
        """Test method."""
        assert ComposeConfigFile.I.service_app_tmpfs() == [
            Path("home/appuser"),
            Path("tmp"),
            Path("pyrig-webapp/.states"),
            Path("pyrig-webapp/.web"),
            Path("pyrig-webapp/assets/external"),
            Path("pyrig-webapp/reflex.lock"),
            Path("pyrig-webapp/uploaded_files"),
        ]

    def test_service_hooks_are_extensible(self) -> None:
        """Test method."""

        class PluginComposeConfigFile(ComposeConfigFile):
            @override
            def service_app_environment(self) -> dict[str, Any]:
                return {**super().service_app_environment(), "APP_MODE": "production"}

            @override
            def service_app_health_check(self) -> dict[str, Any]:
                return {**super().service_app_health_check(), "interval": "30s"}

            @override
            def service_web_server_environment(self) -> dict[str, Any]:
                return {**super().service_web_server_environment(), "EXTRA": "value"}

            @override
            def service_web_server_depends_on(self) -> dict[str, Any]:
                return {
                    **super().service_web_server_depends_on(),
                    self.service_app_name(): {"condition": "service_started"},
                }

            @override
            def service_web_server_health_check(self) -> dict[str, Any]:
                return {**super().service_web_server_health_check(), "interval": "30s"}

            @override
            def service_web_server_cap_add(self) -> list[str]:
                return [*super().service_web_server_cap_add(), "CHOWN"]

            @override
            def service_web_server_ports(self) -> list[dict[str, Any]]:
                return [
                    *super().service_web_server_ports(),
                    self.port(9090, 9090),
                ]

            @override
            def service_web_server_volumes(self) -> list[dict[str, Any]]:
                return [
                    *super().service_web_server_volumes(),
                    self.volume(Path("extra"), Path("extra")),
                ]

        compose = PluginComposeConfigFile()
        services = compose.services_configs()
        assert services["app"]["environment"] == {
            "APP_MODE": "production",
        }
        assert services["app"]["healthcheck"] == {
            **ComposeConfigFile.I.service_app_health_check(),
            "interval": "30s",
        }
        web_server = services["web-server"]
        assert web_server["environment"] == {
            "EXTRA": "value",
            "SITE_ADDRESS": "${SITE_ADDRESS:-localhost}",
        }
        assert web_server["depends_on"] == {"app": {"condition": "service_started"}}
        assert web_server["healthcheck"] == {
            **ComposeConfigFile.I.service_web_server_health_check(),
            "interval": "30s",
        }
        assert web_server["cap_add"] == ["CHOWN", "NET_BIND_SERVICE"]
        assert web_server["ports"] == [
            {
                "target": 443,
                "published": 8443,
                "host_ip": "${BIND_IP:-127.0.0.1}",
            },
            {
                "target": 443,
                "published": 8443,
                "host_ip": "${BIND_IP:-127.0.0.1}",
                "protocol": "udp",
            },
            {
                "target": 80,
                "published": 8080,
                "host_ip": "${BIND_IP:-127.0.0.1}",
            },
            {"target": 9090, "published": 9090},
        ]
        assert web_server["volumes"] == [
            *sorted(
                ComposeConfigFile.I.service_web_server_volumes(),
                key=lambda volume: volume["target"],
            ),
            {"type": "volume", "source": "extra", "target": "/extra"},
        ]

    def test_service_web_server(self) -> None:
        """Test method."""
        assert ComposeConfigFile.I.service_web_server() == {
            "image": ComposeConfigFile.I.image_from_resource(
                *WebServer.I.container_image(),
            ),
            "pull_policy": "always",
            "environment": {
                "SITE_ADDRESS": "${SITE_ADDRESS:-localhost}",
            },
            "ports": [
                {
                    "target": 443,
                    "published": 8443,
                    "host_ip": "${BIND_IP:-127.0.0.1}",
                },
                {
                    "target": 443,
                    "published": 8443,
                    "host_ip": "${BIND_IP:-127.0.0.1}",
                    "protocol": "udp",
                },
                {
                    "target": 80,
                    "published": 8080,
                    "host_ip": "${BIND_IP:-127.0.0.1}",
                },
            ],
            "volumes": [
                {"type": "volume", "source": "web-server-data", "target": "/data"},
                {
                    "type": "bind",
                    "source": "./caddy",
                    "target": "/etc/caddy",
                    "read_only": True,
                },
            ],
            "depends_on": {"app": {"condition": "service_healthy"}},
            "restart": "always",
            "healthcheck": ComposeConfigFile.I.service_web_server_health_check(),
            "deploy": {
                "resources": {
                    "limits": {
                        "cpus": "1",
                        "memory": "1G",
                    },
                },
            },
            "read_only": True,
            "cap_drop": ["ALL"],
            "cap_add": ["NET_BIND_SERVICE"],
            "security_opt": ["no-new-privileges:true"],
        }

    def test_service_web_server_cap_add(self) -> None:
        """Test method."""
        assert ComposeConfigFile.I.service_web_server_cap_add() == ["NET_BIND_SERVICE"]

    def test_service_web_server_cpus(self) -> None:
        """Test method."""
        assert ComposeConfigFile.I.service_web_server_cpus() == 1

    def test_service_web_server_depends_on(self) -> None:
        """Test method."""
        assert ComposeConfigFile.I.service_web_server_depends_on() == {
            "app": {"condition": "service_healthy"},
        }

    def test_service_web_server_environment(self) -> None:
        """Test method."""
        assert ComposeConfigFile.I.service_web_server_environment() == {
            "SITE_ADDRESS": "${SITE_ADDRESS:-localhost}",
        }

    def test_service_web_server_health_check(self) -> None:
        """Test method."""
        assert ComposeConfigFile.I.service_web_server_health_check() == {
            "test": ["CMD", "curl", "--fail", "http://localhost:2019/config/"],
            "start_period": "10s",
            "start_interval": "1s",
        }

    def test_service_web_server_memory(self) -> None:
        """Test method."""
        assert ComposeConfigFile.I.service_web_server_memory() == "1G"

    def test_service_web_server_ports(self) -> None:
        """Test method."""
        assert ComposeConfigFile.I.service_web_server_ports() == [
            {
                "target": 80,
                "published": 8080,
                "host_ip": "${BIND_IP:-127.0.0.1}",
            },
            {
                "target": 443,
                "published": 8443,
                "host_ip": "${BIND_IP:-127.0.0.1}",
            },
            {
                "target": 443,
                "published": 8443,
                "host_ip": "${BIND_IP:-127.0.0.1}",
                "protocol": "udp",
            },
        ]

    def test_service_web_server_pull_policy(self) -> None:
        """Test method."""
        assert ComposeConfigFile.I.service_web_server_pull_policy() == "always"

    def test_service_web_server_settings(self) -> None:
        """Test method."""
        assert ComposeConfigFile.I.service_web_server_settings() == {
            "image": WebServer.I.container_image(),
            "pull_policy": "always",
            "environment": {"SITE_ADDRESS": "${SITE_ADDRESS:-localhost}"},
            "ports": [
                {
                    "target": 80,
                    "published": 8080,
                    "host_ip": "${BIND_IP:-127.0.0.1}",
                },
                {
                    "target": 443,
                    "published": 8443,
                    "host_ip": "${BIND_IP:-127.0.0.1}",
                },
                {
                    "target": 443,
                    "published": 8443,
                    "host_ip": "${BIND_IP:-127.0.0.1}",
                    "protocol": "udp",
                },
            ],
            "volumes": [
                {
                    "type": "bind",
                    "source": "./caddy",
                    "target": "/etc/caddy",
                    "read_only": True,
                },
                {"type": "volume", "source": "web-server-data", "target": "/data"},
            ],
            "depends_on": {"app": {"condition": "service_healthy"}},
            "health_check": ComposeConfigFile.I.service_web_server_health_check(),
            "cap_add": ["NET_BIND_SERVICE"],
            "cpus": ComposeConfigFile.I.service_web_server_cpus(),
            "memory": ComposeConfigFile.I.service_web_server_memory(),
        }

    def test_service_web_server_volumes(self) -> None:
        """Test method."""
        assert ComposeConfigFile.I.service_web_server_volumes() == [
            {
                "type": "bind",
                "source": "./caddy",
                "target": "/etc/caddy",
                "read_only": True,
            },
            {"type": "volume", "source": "web-server-data", "target": "/data"},
        ]

    def test_services(self) -> None:
        """Test method."""
        compose = ComposeConfigFile.I
        assert compose.services() == (
            compose.service_app,
            compose.service_web_server,
        )
        assert compose.services_configs() == {
            "app": compose.service_app(),
            "web-server": compose.service_web_server(),
        }

    def test_volume_name_web_server_data(self) -> None:
        """Test method."""
        assert ComposeConfigFile.I.volume_name_web_server_data() == "web-server-data"
