"""Generate the web app host firewall setup script."""

from pathlib import Path
from typing import override

from pyrig.core.subprocesses import Args

from pyrig_webapp.rig.configs.base.host_shell import HostShellConfigFile
from pyrig_webapp.rig.tools.host import Host
from pyrig_webapp.rig.tools.web_app.server import WebServer


class AllowPortsHostShellConfigFile(HostShellConfigFile):
    """Generate a script that configures the host INPUT firewall."""

    @override
    def script(self) -> str:
        """Return the iptables and systemd setup commands."""
        create_directory = Host.I.make_directory_args(
            self.rules_path().parent.as_posix(),
            parents=True,
        )
        write_rules = Host.I.file_writer_args(self.rules_path().as_posix())
        write_ipv6_rules = Host.I.file_writer_args(
            self.rules_path(ipv6=True).as_posix(),
        )
        write_service = Host.I.file_writer_args(self.service_path().as_posix())
        enable_service = Host.I.enable_service_args(
            service=self.service_filename(),
            now=True,
        )
        return f"""{Host.I.sudo_args(*create_directory)}
{Host.I.sudo_args(*write_rules)} <<'EOF'
{self.rules()}
EOF

{Host.I.sudo_args(*write_ipv6_rules)} <<'EOF'
{self.rules(ipv6=True)}
EOF

{Host.I.sudo_args(*write_service)} <<'EOF'
[Service]
Type=oneshot
ExecStart={self.load_rules_args()}
ExecStart={self.load_rules_args(ipv6=True)}

[Install]
WantedBy=multi-user.target
EOF

{Host.I.sudo_args(*enable_service)}
"""

    @override
    def stem(self) -> str:
        """Return the firewall script filename stem."""
        return "allow-ports"

    def load_rules_args(self, *args: str, ipv6: bool = False) -> Args:
        """Return the command loading the firewall rules.

        Args:
            *args: Additional arguments before the rules file.
            ipv6: Load the IPv6 rules.

        Returns:
            The command and its arguments.
        """
        return Host.I.firewall_manager_args(
            *args,
            file=self.rules_path(ipv6=ipv6),
            ipv6=ipv6,
            wait=True,
            noflush=True,
        )

    def rules(self, *, ipv6: bool = False) -> str:
        """Return the INPUT firewall rules.

        Args:
            ipv6: Generate IPv6 rules instead of IPv4 rules.

        Returns:
            The rules in iptables-restore format.
        """
        http_port = WebServer.I.http_port()
        http_host_port = WebServer.I.http_host_port()
        https_port = WebServer.I.https_port()
        https_host_port = WebServer.I.https_host_port()
        udp_https = (
            f"--append INPUT --protocol udp --destination-port {https_host_port} "
            f"--match conntrack --ctstate DNAT --ctorigdstport {https_port} "
            "--jump ACCEPT"
        )
        tcp_https = (
            f"--append INPUT --protocol tcp --destination-port {https_host_port} "
            f"--match conntrack --ctstate DNAT --ctorigdstport {https_port} "
            "--jump ACCEPT"
        )
        tcp_http = (
            f"--append INPUT --protocol tcp --destination-port {http_host_port} "
            f"--match conntrack --ctstate DNAT --ctorigdstport {http_port} "
            "--jump ACCEPT"
        )
        ssh = (
            "--append INPUT --protocol tcp --destination-port 22 "
            "--match conntrack --ctstate NEW --jump ACCEPT"
        )
        icmp = "ipv6-icmp" if ipv6 else "icmp"
        rejection = "icmp6-adm-prohibited" if ipv6 else "icmp-host-prohibited"
        return f"""*filter
--flush INPUT
--policy INPUT ACCEPT
{udp_https}
{tcp_https}
{tcp_http}
--append INPUT --match conntrack --ctstate RELATED,ESTABLISHED --jump ACCEPT
--append INPUT --protocol {icmp} --jump ACCEPT
--append INPUT --in-interface lo --jump ACCEPT
{ssh}
--append INPUT --jump REJECT --reject-with {rejection}
COMMIT"""

    def service_path(self) -> Path:
        """Return the system service unit path."""
        return Host.I.service_dir() / self.service_filename()

    def rules_path(self, *, ipv6: bool = False) -> Path:
        """Return the iptables rules path.

        Args:
            ipv6: Select the IPv6 rules.

        Returns:
            The rules file path.
        """
        return Host.I.firewall_manager_dir() / self.rules_filename(ipv6=ipv6)

    def service_filename(self) -> str:
        """Return the systemd service filename."""
        return "allow-ports.service"

    def rules_filename(self, *, ipv6: bool = False) -> str:
        """Return the iptables rules filename.

        Args:
            ipv6: Select the IPv6 rules.

        Returns:
            The rules filename.
        """
        return "allow-ports-v6.rules" if ipv6 else "allow-ports.rules"
