"""Test module."""

from pathlib import Path

from pyrig_webapp.rig.configs.web_app.forward_ports import (
    ForwardPortsHostShellConfigFile,
)


class TestForwardPortsHostShellConfigFile:
    """Test class."""

    def test_load_rules_args(self) -> None:
        """Test method."""
        assert tuple(ForwardPortsHostShellConfigFile.I.load_rules_args()) == (
            "nft",
            "--file=/etc/nftables.d/web-port-forwarding.nft",
        )

    def test_redirect_chain_name(self) -> None:
        """Test method."""
        assert (
            ForwardPortsHostShellConfigFile.I.redirect_chain_name() == "port_redirects"
        )

    def test_rules_dir(self) -> None:
        """Test method."""
        assert ForwardPortsHostShellConfigFile.I.rules_dir() == Path("/etc/nftables.d")

    def test_rules_filename(self) -> None:
        """Test method."""
        assert (
            ForwardPortsHostShellConfigFile.I.rules_filename()
            == "web-port-forwarding.nft"
        )

    def test_rules_path(self) -> None:
        """Test method."""
        assert ForwardPortsHostShellConfigFile.I.rules_path() == Path(
            "/etc/nftables.d/web-port-forwarding.nft",
        )

    def test_script(self) -> None:
        """Test method."""
        script = ForwardPortsHostShellConfigFile.I.script()
        assert "destroy table inet web_port_forwarding" in script
        assert "table inet web_port_forwarding {" in script
        assert "type nat hook prerouting priority dstnat;" in script
        assert "jump port_redirects" in script
        assert "type nat hook output priority dstnat;" in script
        assert "fib daddr type local jump port_redirects" in script
        assert "chain port_redirects {" in script
        assert "tcp dport 80 redirect to :8080" in script
        assert "tcp dport 443 redirect to :8443" in script
        assert "udp dport 443 redirect to :8443" in script
        assert "ExecStart=nft --file=/etc/nftables.d/web-port-forwarding.nft" in script
        assert "systemctl enable --now web-port-forwarding.service\n" in script
        assert "web-firewall" not in script
        assert "web_allow" not in script
        assert "iptables-nft" not in script

    def test_service_filename(self) -> None:
        """Test method."""
        assert (
            ForwardPortsHostShellConfigFile.I.service_filename()
            == "web-port-forwarding.service"
        )

    def test_service_path(self) -> None:
        """Test method."""
        assert ForwardPortsHostShellConfigFile.I.service_path() == Path(
            "/etc/systemd/system/web-port-forwarding.service",
        )

    def test_stem(self) -> None:
        """Test method."""
        assert ForwardPortsHostShellConfigFile.I.stem() == "forward-ports"
        assert (
            ForwardPortsHostShellConfigFile.I.path().as_posix()
            == "scripts/host/forward-ports.sh"
        )

    def test_table_filename_stem(self) -> None:
        """Test method."""
        assert (
            ForwardPortsHostShellConfigFile.I.table_filename_stem()
            == "web-port-forwarding"
        )

    def test_table_name(self) -> None:
        """Test method."""
        assert ForwardPortsHostShellConfigFile.I.table_name() == "web_port_forwarding"
