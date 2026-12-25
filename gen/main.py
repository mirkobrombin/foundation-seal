"""Makes a signed text with the Python library."""

import base64
import hashlib
import hmac
import struct


def mac(key, data):
    return hmac.new(key, data, hashlib.sha256).digest()


secret = bytes(range(32))
message = struct.pack(">Q", 2000) + "ciao è".encode()
purpose = b"cookie:id"
key = mac(secret, b"seal v1 sign")
tag = mac(key, struct.pack(">Q", len(purpose)) + purpose + message)
print(base64.urlsafe_b64encode(message + tag).decode().rstrip("="))
