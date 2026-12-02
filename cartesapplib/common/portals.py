"""Portal address configuration shared by the wallet and ledger apps.

Both apps accept an optional config dict (``WALLET_CONFIG`` / ``LEDGER_CONFIG``)
that may override any of the portal addresses below. Validation is strict:
unknown keys and malformed addresses raise at startup instead of silently
falling back to the defaults (a typo would otherwise leave the default portal
accepting deposits while the intended one is rejected).
"""
import re
from typing import Any, Dict, Iterable

DEFAULT_PORTAL_ADDRESSES: Dict[str, str] = {
    "ether_portal_address":          "0xC7829a00574B87F34C57F836816EC5A860509faC",
    "erc20_portal_address":          "0x42a32B3bB9d7BB2C804d5a4341a202Cf7d385F35",
    "erc721_portal_address":         "0xD6ca09e7aE4479959b4b4798686D9AE32aa500f1",
    "erc1155_single_portal_address": "0xA857628CC45E0C5Ee627a048aF4126D50DBcCb9a",
    "erc1155_batch_portal_address":  "0xf771D017718350bb771548Bef2F5b67668C60d1d",
}

PORTAL_KEYS = tuple(DEFAULT_PORTAL_ADDRESSES)

_ADDRESS_RE = re.compile(r"^0x[0-9a-fA-F]{40}$")


def validate_config(config: Any, allowed_keys: Iterable[str], name: str) -> None:
    """Raise if config is not a dict or has keys outside allowed_keys."""
    if not isinstance(config, dict):
        raise Exception(f"{name} is not a dict")
    unknown = sorted(set(config) - set(allowed_keys))
    if unknown:
        raise Exception(f"{name} has unknown keys {unknown} (allowed: {sorted(allowed_keys)})")


def validate_address(value: Any, key: str, name: str) -> str:
    """Return value if it is a 0x-prefixed 20-byte hex address, otherwise raise."""
    if not isinstance(value, str) or not _ADDRESS_RE.match(value):
        raise Exception(f"{name} {key} is not a valid address: {value!r}")
    return value


def resolve_portal_addresses(config: Dict[str, Any], name: str) -> Dict[str, str]:
    """Portal addresses from config, falling back to the defaults for keys not present."""
    return {
        key: validate_address(config[key], key, name) if key in config else default
        for key, default in DEFAULT_PORTAL_ADDRESSES.items()
    }
