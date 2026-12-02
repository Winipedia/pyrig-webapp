"""Test module."""

from pathlib import Path

from pyrig_webapp.rig.configs.web_app.allow_ports import (
    AllowPortsHostShellConfigFile,
)


class TestAllowPortsHostShellConfigFile:
    """Test class."""

    def test_load_rules_args(self) -> None:
        """Test method."""
        assert tuple(AllowPortsHostShellConfigFile.I.load_rules_args()) == (
            "iptables-restore",
            "--wait",
            "--noflush",
            "/etc/iptables/allow-ports.rules",
        )
        assert tuple(AllowPortsHostShellConfigFile.I.load_rules_args("--test")) == (
            "iptables-restore",
            "--wait",
            "--noflush",
            "--test",
            "/etc/iptables/allow-ports.rules",
        )
        assert tuple(AllowPortsHostShellConfigFile.I.load_rules_args(ipv6=True)) == (
            "ip6tables-restore",
            "--wait",
            "--noflush",
            "/etc/iptables/allow-ports-v6.rules",
        )

    def test_rules(self) -> None:
        """Test method."""
        ipv4 = AllowPortsHostShellConfigFile.I.rules()
        ipv6 = AllowPortsHostShellConfigFile.I.rules(ipv6=True)
        assert "--protocol icmp --jump ACCEPT" in ipv4
        assert "--reject-with icmp-host-prohibited" in ipv4
        assert "--protocol ipv6-icmp --jump ACCEPT" in ipv6
        assert "--reject-with icmp6-adm-prohibited" in ipv6
        assert "--ctorigdstport 80 --jump ACCEPT" in ipv6
        assert "--ctorigdstport 443 --jump ACCEPT" in ipv6
        assert "--destination-port 22 --match conntrack --ctstate NEW" in ipv6

    def test_rules_filename(self) -> None:
        """Test method."""
        assert AllowPortsHostShellConfigFile.I.rules_filename() == "allow-ports.rules"
        assert (
            AllowPortsHostShellConfigFile.I.rules_filename(ipv6=True)
            == "allow-ports-v6.rules"
        )

    def test_rules_path(self) -> None:
        """Test method."""
        assert AllowPortsHostShellConfigFile.I.rules_path() == Path(
            "/etc/iptables/allow-ports.rules",
        )
        assert AllowPortsHostShellConfigFile.I.rules_path(ipv6=True) == Path(
            "/etc/iptables/allow-ports-v6.rules",
        )

    def test_script(self) -> None:
        """Test method."""
        script = AllowPortsHostShellConfigFile.I.script()
        assert "*filter\n--flush INPUT\n--policy INPUT ACCEPT\n" in script
        assert (
            "--protocol udp --destination-port 8443 --match conntrack "
            "--ctstate DNAT --ctorigdstport 443 --jump ACCEPT"
        ) in script
        assert (
            "--protocol tcp --destination-port 8443 --match conntrack "
            "--ctstate DNAT --ctorigdstport 443 --jump ACCEPT"
        ) in script
        assert (
            "--protocol tcp --destination-port 8080 --match conntrack "
            "--ctstate DNAT --ctorigdstport 80 --jump ACCEPT"
        ) in script
        assert "--ctstate RELATED,ESTABLISHED --jump ACCEPT" in script
        assert "--protocol icmp --jump ACCEPT" in script
        assert "--protocol ipv6-icmp --jump ACCEPT" in script
        assert "--in-interface lo --jump ACCEPT" in script
        assert (
            "--protocol tcp --destination-port 22 --match conntrack "
            "--ctstate NEW --jump ACCEPT"
        ) in script
        assert "--jump REJECT --reject-with icmp-host-prohibited\nCOMMIT" in script
        assert "--jump REJECT --reject-with icmp6-adm-prohibited\nCOMMIT" in script
        assert (
            "ExecStart=iptables-restore --wait --noflush "
            "/etc/iptables/allow-ports.rules"
        ) in script
        assert (
            "ExecStart=ip6tables-restore --wait --noflush "
            "/etc/iptables/allow-ports-v6.rules"
        ) in script
        assert "systemctl enable --now allow-ports.service\n" in script

    def test_service_filename(self) -> None:
        """Test method."""
        assert (
            AllowPortsHostShellConfigFile.I.service_filename() == "allow-ports.service"
        )

    def test_service_path(self) -> None:
        """Test method."""
        assert AllowPortsHostShellConfigFile.I.service_path() == Path(
            "/etc/systemd/system/allow-ports.service",
        )

    def test_stem(self) -> None:
        """Test method."""
        assert AllowPortsHostShellConfigFile.I.stem() == "allow-ports"
        assert AllowPortsHostShellConfigFile.I.path().as_posix() == (
            "scripts/host/allow-ports.sh"
        )
