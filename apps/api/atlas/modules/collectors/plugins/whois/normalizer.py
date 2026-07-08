from __future__ import annotations

from typing import Any


def _contact_block(contact: dict[str, Any] | None) -> dict[str, Any] | None:
    if not contact:
        return None
    return {
        "name": contact.get("name"),
        "company": contact.get("company"),
        "email": contact.get("email_address"),
        "phone": contact.get("phone") or contact.get("phone_number"),
        "street": contact.get("street"),
        "city": contact.get("city"),
        "state": contact.get("state"),
        "zip_code": contact.get("zip_code"),
        "country_name": contact.get("country_name"),
        "country_code": contact.get("country_code"),
    }


def normalize_whoisfreaks(domain: str, payload: dict[str, Any]) -> dict[str, Any]:
    registrar = payload.get("domain_registrar") or {}
    registrant = payload.get("registrant_contact") or {}

    return {
        "domain": domain or payload.get("domain_name"),
        "source": "whoisfreaks",
        "domain_registered": payload.get("domain_registered"),
        "query_time": payload.get("query_time"),
        "whois_server": payload.get("whois_server"),
        "registrar": registrar.get("registrar_name"),
        "registrar_iana_id": registrar.get("iana_id"),
        "registrar_website": registrar.get("website_url"),
        "registrar_email": registrar.get("email_address"),
        "registrar_phone": registrar.get("phone_number"),
        "creation_date": payload.get("create_date"),
        "expiration_date": payload.get("expiry_date"),
        "updated_date": payload.get("update_date"),
        "name_servers": payload.get("name_servers") or [],
        "status": payload.get("domain_status") or [],
        "secure_dns": payload.get("secure_dns"),
        "domain_handle": payload.get("domain_handle"),
        "org": registrant.get("company"),
        "country": registrant.get("country_name") or registrant.get("country_code"),
        "registrant": _contact_block(registrant),
        "administrative_contact": _contact_block(payload.get("administrative_contact")),
        "technical_contact": _contact_block(payload.get("technical_contact")),
        "billing_contact": _contact_block(payload.get("billing_contact")),
        "abuse_contact": _contact_block(payload.get("abuse_contact")),
        "registry_data": payload.get("registry_data"),
        "whois_raw": payload.get("whois_raw_domain"),
    }


# Legacy normalizer kept for backward-compatible tests
def normalize_whois(domain: str, record: Any) -> dict[str, Any]:
    from types import SimpleNamespace

    if isinstance(record, dict):
        return normalize_whoisfreaks(domain, record)

    def _first(value: Any) -> Any:
        if isinstance(value, (list, tuple)):
            return value[0] if value else None
        return value

    def _as_list(value: Any) -> list[Any]:
        if value is None:
            return []
        if isinstance(value, list):
            return value
        if isinstance(value, tuple):
            return list(value)
        return [value]

    return {
        "domain": domain,
        "source": "legacy",
        "registrar": _first(getattr(record, "registrar", None)),
        "creation_date": str(_first(getattr(record, "creation_date", None)))
        if getattr(record, "creation_date", None)
        else None,
        "expiration_date": str(_first(getattr(record, "expiration_date", None)))
        if getattr(record, "expiration_date", None)
        else None,
        "updated_date": str(_first(getattr(record, "updated_date", None)))
        if getattr(record, "updated_date", None)
        else None,
        "name_servers": _as_list(getattr(record, "name_servers", None)),
        "status": _as_list(getattr(record, "status", None)),
        "emails": _as_list(getattr(record, "emails", None)),
        "org": _first(getattr(record, "org", None)),
        "country": _first(getattr(record, "country", None)),
    }
