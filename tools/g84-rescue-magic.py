#!/usr/bin/env python3
# Put the Iskratel Innbox G84 bootloader into its "TC Rescue Page" without
# pressing reset: run this on a Linux host in the same Ethernet segment,
# then power-cycle the G84. During its first seconds the bootloader accepts
# a broadcast frame with ethertype 0x07b4 and this 64-byte payload, stops
# booting and starts httpd on 192.168.1.1.
#
# Usage (root): g84-rescue-magic.py <interface> [seconds]
import socket
import sys
import time

PAYLOAD = bytes.fromhex(
    "0524bef6d8a5431cd9d0c26fb1c38c54f56d2174f07afbbc6941aca2c7e41b1e"
    "05ae47fa40514d2629cf16b32193dff8c1564d659812ba77bda25fe9a0b4ef61")

iface = sys.argv[1]
seconds = float(sys.argv[2]) if len(sys.argv) > 2 else 120

s = socket.socket(socket.AF_PACKET, socket.SOCK_RAW)
s.bind((iface, 0))
frame = b"\xff" * 6 + s.getsockname()[4] + b"\x07\xb4" + PAYLOAD

end = time.time() + seconds
while time.time() < end:
    s.send(frame)
    time.sleep(0.02)
