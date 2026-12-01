"""Generate the web app host port forwarding setup script."""

from pathlib import Path
from typing import override

from pyrig.core.subprocesses import Args
from pyrig_runtime.core.strings import snake_to_kebab_case

from pyrig_webapp.rig.configs.base.host_shell import HostShellConfigFile
from pyrig_webapp.rig.tools.host import Host
from pyrig_webapp.rig.tools.web_app.server import WebServer


class ForwardPortsHostShellConfigFile(HostShellConfigFile):
    """Generate a script that persistently forwards the host web ports."""

    @override
    def script(self) -> str:
        """Return the nftables and systemd setup commands."""
        http_port = WebServer.I.http_port()
        http_host_port = WebServer.I.http_host_port()
        https_port = WebServer.I.https_port()
        https_host_port = WebServer.I.https_host_port()
        table_name = self.table_name()
        redirect_chain_name = self.redirect_chain_name()
        create_directory = Host.I.make_directory_args(
            self.rules_dir().as_posix(),
            parents=True,
        )
        enable_service = Host.I.enable_service_args(
            service=self.service_filename(),
            now=True,
        )
        write_rules = Host.I.file_writer_args(self.rules_path().as_posix())
        write_service = Host.I.file_writer_args(self.service_path().as_posix())
        return f"""{Host.I.sudo_args(*create_directory)}
{Host.I.sudo_args(*write_rules)} <<'EOF'
destroy table inet {table_name}
table inet {table_name} {{
    chain prerouting {{
        type nat hook prerouting priority dstnat;
        jump {redirect_chain_name}
    }}
    chain output {{
        type nat hook output priority dstnat;
        fib daddr type local jump {redirect_chain_name}
    }}
    chain {redirect_chain_name} {{
        tcp dport {http_port} redirect to :{http_host_port}
        tcp dport {https_port} redirect to :{https_host_port}
        udp dport {https_port} redirect to :{https_host_port}
    }}
}}
EOF

{Host.I.sudo_args(*write_service)} <<'EOF'
[Service]
Type=oneshot
ExecStart={self.load_rules_args()}

[Install]
WantedBy=multi-user.target
EOF

{Host.I.sudo_args(*enable_service)}
"""

    @override
    def stem(self) -> str:
        """Return the forwarding script filename stem."""
        return "forward-ports"

    def load_rules_args(self, *args: str) -> Args:
        """Return an nftables command that loads the forwarding rules.

        Args:
            *args: Additional arguments before the rules file option.

        Returns:
            The command and its arguments.
        """
        return Host.I.firewall_args(*args, path=self.rules_path())

    def redirect_chain_name(self) -> str:
        """Return the shared nftables redirect chain name."""
        return "port_redirects"

    def service_path(self) -> Path:
        """Return the system service unit path."""
        return Path("/etc/systemd/system") / self.service_filename()

    def rules_path(self) -> Path:
        """Return the nftables rules path."""
        return self.rules_dir() / self.rules_filename()

    def service_filename(self) -> str:
        """Return the systemd service filename."""
        return f"{self.table_filename_stem()}.service"

    def rules_dir(self) -> Path:
        """Return the directory containing nftables rules."""
        return Path("/etc/nftables.d")

    def rules_filename(self) -> str:
        """Return the nftables rules filename."""
        return f"{self.table_filename_stem()}.nft"

    def table_filename_stem(self) -> str:
        """Return the table name formatted for filenames."""
        return snake_to_kebab_case(self.table_name())

    def table_name(self) -> str:
        """Return the nftables table name."""
        return "web_port_forwarding"
