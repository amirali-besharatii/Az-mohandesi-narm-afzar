"""Exercise 2: display metadata for 100 packets on a selected interface.

Only packet metadata is printed. Payload contents are never displayed or saved.
Run only on systems and networks you are authorized to inspect.
"""
from __future__ import annotations

import sys
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class PacketInfo:
    number: int
    source: str
    destination: str
    protocol: str
    source_port: int | None
    destination_port: int | None
    size: int


def _layer(packet: Any, layer_name: str) -> Any | None:
    """Return a Scapy layer when present, without requiring Scapy in tests."""
    try:
        from scapy.layers.inet import IP, TCP, UDP, ICMP
        from scapy.layers.inet6 import IPv6, ICMPv6EchoRequest, ICMPv6EchoReply
        from scapy.layers.l2 import ARP
        layers = {
            "IP": IP, "IPv6": IPv6, "TCP": TCP, "UDP": UDP,
            "ICMP": ICMP, "ICMPv6EchoRequest": ICMPv6EchoRequest,
            "ICMPv6EchoReply": ICMPv6EchoReply, "ARP": ARP,
        }
        cls = layers.get(layer_name)
        if cls is None or not packet.haslayer(cls):
            return None
        return packet[cls]
    except ImportError as exc:
        raise RuntimeError(
            "Scapy nasb nist. Dastoor-e python -m pip install -r requirements.txt ra ejra konid."
        ) from exc


def packet_to_info(packet: Any, number: int) -> PacketInfo:
    """Extract addresses, protocol, optional ports, and full frame size."""
    ip = _layer(packet, "IP")
    ipv6 = _layer(packet, "IPv6")
    arp = _layer(packet, "ARP")

    if ip is not None:
        source, destination = ip.src, ip.dst
    elif ipv6 is not None:
        source, destination = ipv6.src, ipv6.dst
    elif arp is not None:
        source, destination = arp.psrc, arp.pdst
    else:
        source, destination = "Namashkhas", "Namashkhas"

    tcp = _layer(packet, "TCP")
    udp = _layer(packet, "UDP")
    icmp = _layer(packet, "ICMP")
    icmp6_request = _layer(packet, "ICMPv6EchoRequest")
    icmp6_reply = _layer(packet, "ICMPv6EchoReply")

    source_port = destination_port = None
    if tcp is not None:
        protocol = "TCP"
        source_port, destination_port = int(tcp.sport), int(tcp.dport)
    elif udp is not None:
        protocol = "UDP"
        source_port, destination_port = int(udp.sport), int(udp.dport)
    elif icmp is not None:
        protocol = "ICMP"
    elif icmp6_request is not None or icmp6_reply is not None:
        protocol = "ICMPv6"
    elif arp is not None:
        protocol = "ARP"
    elif ip is not None:
        protocol = f"IP (Shomare protocol {int(ip.proto)})"
    elif ipv6 is not None:
        protocol = f"IPv6 (Header-e baadi {int(ipv6.nh)})"
    else:
        protocol = "Sayer"

    return PacketInfo(
        number=number,
        source=str(source),
        destination=str(destination),
        protocol=protocol,
        source_port=source_port,
        destination_port=destination_port,
        size=len(packet),
    )


def list_interfaces() -> list[str]:
    """Return interface identifiers reported by Scapy."""
    try:
        from scapy.all import get_if_list
    except ImportError as exc:
        raise RuntimeError(
            "Scapy nasb nist. Ebteda vabastegi-haye tamrin ra nasb konid."
        ) from exc
    return list(get_if_list())


def choose_interface(interfaces: list[str], input_fn=input, output_fn=print) -> str | None:
    """Ask the user to select one interface by its displayed number."""
    if not interfaces:
        output_fn("Hich kart-e shabakei tavasot Scapy shenasaei nashod.")
        return None

    output_fn("\nKart-haye shabake-ye shenasaei-shode:")
    for index, name in enumerate(interfaces, start=1):
        output_fn(f"{index}. {name}")

    while True:
        answer = input_fn("Shomare-ye kart-e shabake ra entekhab konid (0 baraye khorooj): ").strip()
        if answer == "0":
            return None
        if answer.isdigit() and 1 <= int(answer) <= len(interfaces):
            return interfaces[int(answer) - 1]
        output_fn("Entekhab namotabar ast; shomare-ye yeki az gozineha ra vared konid.")


def print_packet(info: PacketInfo, output_fn=print) -> None:
    """Print packet metadata only; never print packet payload."""
    ports = ""
    if info.source_port is not None and info.destination_port is not None:
        ports = f" | Port-e mabda: {info.source_port} | Port-e maghsad: {info.destination_port}"
    output_fn(
        f"Baste-ye {info.number:03d} | Mabda: {info.source} | Maghsad: {info.destination}"
        f" | Protocol: {info.protocol}{ports} | Andaze: {info.size} byte"
    )


def capture_packets(interface: str, count: int = 100) -> None:
    """Capture a fixed number of packets and display their metadata."""
    if count <= 0:
        raise ValueError("Tedade basteha bayad bishtar az sefr bashad.")

    try:
        from scapy.all import sniff
    except ImportError as exc:
        raise RuntimeError(
            "Scapy nasb nist. Dastoor-e python -m pip install -r requirements.txt ra ejra konid."
        ) from exc

    print(f"Dar hale namayesh-e {count} baste rooye rabete '{interface}'...")
    print("Faghat metadata-ye basteha namayesh dade mishavad; mohtavaye anha khande ya zakhire nemishavad.")
    packet_number = 0

    def display(packet: Any) -> None:
        nonlocal packet_number
        packet_number += 1
        print_packet(packet_to_info(packet, packet_number))

    sniff(iface=interface, count=count, prn=display, store=False)
    print(f"\nDaryaft va namayesh-e {packet_number} baste be payan resid.")


def main() -> int:
    print("=== Namayesh-e bastehaye shabake | Tamrin 2 ===")
    print("In abzar ra faghat rooye system ya shabakei ejra konid ke mojavez-e barrasi-ye an ra darid.")
    try:
        interfaces = list_interfaces()
        selected = choose_interface(interfaces)
        if selected is None:
            print("Barname payan yaft.")
            return 0
        capture_packets(selected, 100)
    except (RuntimeError, OSError, PermissionError) as exc:
        print(f"Khata: {exc}", file=sys.stderr)
        print(
            "Baraye namayesh-e basteha momken ast ejraye terminal ba dastresi-ye monaseb-e system amel "
            "va nasb-e Npcap (dar Windows) ya libpcap (dar Linux/macOS) lazem bashad.",
            file=sys.stderr,
        )
        return 1
    except KeyboardInterrupt:
        print("\nDaryaft-e basteha tavasot-e karbar motevaghef shod.")
        return 130
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
