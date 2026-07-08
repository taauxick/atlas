"""Test WhoisFreaks endpoints using keys from .env — no secrets printed."""
import asyncio
import os

from dotenv import load_dotenv

load_dotenv()


async def main() -> None:
    from atlas.integrations.whoisfreaks import whoisfreaks_adapter

    domain = "google.com"
    checks = [
        ("WHOIS", whoisfreaks_adapter.lookup_whois(domain)),
        ("DNS", whoisfreaks_adapter.lookup_dns(domain)),
        ("SSL", whoisfreaks_adapter.lookup_ssl(domain)),
    ]

    primary = os.getenv("WHOISFREAKS_API_KEY", "")
    fallback = os.getenv("WHOISFREAKS_API_KEY_FALLBACK", "")
    print("primary configured:", bool(primary), "suffix:", primary[-4:] if primary else "none")
    print("fallback configured:", bool(fallback), "suffix:", fallback[-4:] if fallback else "none")

    for name, coro in checks:
        try:
            result = await coro
            print(f"{name}: OK keys={list(result.keys())[:5]}")
        except Exception as exc:
            print(f"{name}: FAIL {exc}")


if __name__ == "__main__":
    asyncio.run(main())
