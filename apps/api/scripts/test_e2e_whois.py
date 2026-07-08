import asyncio
import httpx

HEADERS = {
    "X-Organization-Id": "org_default",
    "X-User-Id": "user_default",
    "Content-Type": "application/json",
}
BASE = "http://127.0.0.1:8000"


async def main() -> None:
    async with httpx.AsyncClient(timeout=60) as client:
        health = await client.get(f"{BASE}/health")
        print("health", health.status_code, health.json()["success"])

        case_resp = await client.post(
            f"{BASE}/api/v1/cases",
            json={"title": "WhoisFreaks Test", "priority": "HIGH"},
            headers=HEADERS,
        )
        case = case_resp.json()["data"]
        print("case", case["id"])

        inv_resp = await client.post(
            f"{BASE}/api/v1/investigations",
            json={"caseId": case["id"], "target": "google.com"},
            headers=HEADERS,
        )
        inv = inv_resp.json()["data"]
        inv_id = inv["id"]
        print("investigation", inv_id, inv["status"])

        for _ in range(30):
            await asyncio.sleep(2)
            status_resp = await client.get(
                f"{BASE}/api/v1/investigations/{inv_id}",
                headers=HEADERS,
            )
            status = status_resp.json()["data"]["status"]
            print("status", status)
            if status == "COMPLETED":
                break

        evidence_resp = await client.get(
            f"{BASE}/api/v1/investigations/{inv_id}/evidence",
            headers=HEADERS,
        )
        evidence = evidence_resp.json()["data"]
        whois_items = [item for item in evidence if item.get("type") == "WHOIS"]
        print("evidence count", len(evidence))

        if whois_items:
            whois = whois_items[0]["data"]
            print("whois source", whois.get("source"))
            print("registrar", whois.get("registrar"))
            print("org", whois.get("org"))
            print("creation_date", whois.get("creation_date"))
        else:
            print("NO WHOIS EVIDENCE")
            for item in evidence:
                print(" -", item.get("type"), item.get("source"))


if __name__ == "__main__":
    asyncio.run(main())
