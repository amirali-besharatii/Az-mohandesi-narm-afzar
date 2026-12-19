"""Tests for exercise 2 packet metadata parsing."""
from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

MODULE_PATH = (
    Path(__file__).resolve().parents[1]
    / "exercises"
    / "exercise-02-network-packets"
    / "main.py"
)
SPEC = importlib.util.spec_from_file_location("exercise_02", MODULE_PATH)
assert SPEC is not None and SPEC.loader is not None
exercise = importlib.util.module_from_spec(SPEC)
# dataclasses expects dynamically loaded modules to be registered first.
import sys
sys.modules[SPEC.name] = exercise
SPEC.loader.exec_module(exercise)


class PacketMetadataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        try:
            from scapy.layers.inet import IP, TCP, UDP, ICMP
            from scapy.layers.inet6 import IPv6
            from scapy.layers.l2 import ARP, Ether
        except ImportError as exc:
            raise unittest.SkipTest("Scapy is not installed") from exc
        cls.IP, cls.TCP, cls.UDP, cls.ICMP = IP, TCP, UDP, ICMP
        cls.IPv6, cls.ARP, cls.Ether = IPv6, ARP, Ether

    def test_tcp_packet_has_addresses_ports_and_size(self) -> None:
        packet = (
            self.IP(src="192.0.2.1", dst="198.51.100.2")
            / self.TCP(sport=12345, dport=443)
        )
        info = exercise.packet_to_info(packet, 1)
        self.assertEqual(info.source, "192.0.2.1")
        self.assertEqual(info.destination, "198.51.100.2")
        self.assertEqual(info.protocol, "TCP")
        self.assertEqual(info.source_port, 12345)
        self.assertEqual(info.destination_port, 443)
        self.assertEqual(info.size, len(packet))

    def test_udp_packet(self) -> None:
        packet = self.IP(src="192.0.2.3", dst="192.0.2.4") / self.UDP(
            sport=53000, dport=53
        )
        info = exercise.packet_to_info(packet, 2)
        self.assertEqual(info.protocol, "UDP")
        self.assertEqual(info.source_port, 53000)
        self.assertEqual(info.destination_port, 53)

    def test_icmp_has_no_ports(self) -> None:
        packet = self.IP(src="192.0.2.5", dst="192.0.2.6") / self.ICMP()
        info = exercise.packet_to_info(packet, 3)
        self.assertEqual(info.protocol, "ICMP")
        self.assertIsNone(info.source_port)
        self.assertIsNone(info.destination_port)

    def test_ipv6_addresses(self) -> None:
        packet = self.IPv6(src="2001:db8::1", dst="2001:db8::2") / self.UDP(
            sport=1000, dport=2000
        )
        info = exercise.packet_to_info(packet, 4)
        self.assertEqual(info.source, "2001:db8::1")
        self.assertEqual(info.destination, "2001:db8::2")
        self.assertEqual(info.protocol, "UDP")

    def test_arp_addresses(self) -> None:
        packet = self.ARP(psrc="192.0.2.7", pdst="192.0.2.8")
        info = exercise.packet_to_info(packet, 5)
        self.assertEqual(info.protocol, "ARP")
        self.assertEqual(info.source, "192.0.2.7")
        self.assertEqual(info.destination, "192.0.2.8")

    def test_interface_selection_and_exit(self) -> None:
        self.assertEqual(
            exercise.choose_interface(
                ["eth0", "wlan0"], input_fn=lambda _: "2", output_fn=lambda _: None
            ),
            "wlan0",
        )
        self.assertIsNone(
            exercise.choose_interface(
                ["eth0"], input_fn=lambda _: "0", output_fn=lambda _: None
            )
        )

    def test_invalid_capture_count(self) -> None:
        with self.assertRaises(ValueError):
            exercise.capture_packets("lo", 0)


if __name__ == "__main__":
    unittest.main()
