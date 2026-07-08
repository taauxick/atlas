from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class HTTPCollectorConfig:
    timeout_seconds: float = 15.0
    retry_attempts: int = 2
    security_headers: tuple[str, ...] = (
        "strict-transport-security",
        "content-security-policy",
        "x-frame-options",
        "x-content-type-options",
        "referrer-policy",
        "permissions-policy",
        "cross-origin-opener-policy",
        "cross-origin-resource-policy",
    )
