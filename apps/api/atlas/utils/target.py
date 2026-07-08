import re
from urllib.parse import urlparse

from atlas.modules.collectors.base import TargetType


def detect_target_type(target: str) -> TargetType:
    trimmed = target.strip()

    if re.match(r"^https?://", trimmed, re.I):
        return TargetType.URL
    if re.match(r"^[^\s@]+@[^\s@]+\.[^\s@]+$", trimmed):
        return TargetType.EMAIL
    if re.match(
        r"^(?:(?:25[0-5]|2[0-4]\d|[01]?\d\d?)\.){3}(?:25[0-5]|2[0-4]\d|[01]?\d\d?)$",
        trimmed,
    ):
        return TargetType.IP
    if re.match(r"^[a-fA-F0-9]{32,64}$", trimmed):
        return TargetType.HASH
    if re.match(r"^AS\d+$", trimmed, re.I):
        return TargetType.ASN

    return TargetType.DOMAIN


def normalize_target(target: str, target_type: TargetType) -> str:
    trimmed = target.strip().lower()

    if target_type == TargetType.URL:
        try:
            return urlparse(trimmed).geturl()
        except Exception:
            return trimmed
    if target_type == TargetType.DOMAIN:
        return trimmed.replace("www.", "").split("/")[0]
    return trimmed
