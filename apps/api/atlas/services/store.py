from __future__ import annotations

from datetime import datetime, timezone
from typing import Any
from uuid import uuid4

from atlas.utils.target import detect_target_type, normalize_target


class InMemoryStore:
    """Fast in-memory store for local investigations — no database required."""

    def __init__(self) -> None:
        self.cases: dict[str, dict[str, Any]] = {}
        self.investigations: dict[str, dict[str, Any]] = {}
        self.evidence: dict[str, list[dict[str, Any]]] = {}

    async def list_cases(
        self, organization_id: str, page: int = 1, limit: int = 20
    ) -> tuple[list[dict[str, Any]], int]:
        items = [
            c for c in self.cases.values() if c["organizationId"] == organization_id
        ]
        items.sort(key=lambda x: x["createdAt"], reverse=True)
        total = len(items)
        start = (page - 1) * limit
        return items[start : start + limit], total

    async def get_case(self, case_id: str) -> dict[str, Any] | None:
        return self.cases.get(case_id)

    async def create_case(self, **kwargs: Any) -> dict[str, Any]:
        case_id = str(uuid4())
        now = datetime.now(timezone.utc).isoformat()
        case = {
            "id": case_id,
            "organizationId": kwargs["organization_id"],
            "title": kwargs["title"],
            "description": kwargs.get("description"),
            "status": "OPEN",
            "priority": kwargs.get("priority", "MEDIUM"),
            "tags": kwargs.get("tags") or [],
            "isPrivate": kwargs.get("is_private", False),
            "createdById": kwargs["user_id"],
            "assignedToId": None,
            "createdAt": now,
            "updatedAt": now,
            "closedAt": None,
            "investigationCount": 0,
        }
        self.cases[case_id] = case
        return case

    async def update_case(self, case_id: str, **updates: Any) -> dict[str, Any] | None:
        case = self.cases.get(case_id)
        if not case:
            return None
        case.update(updates)
        case["updatedAt"] = datetime.now(timezone.utc).isoformat()
        return case

    async def delete_case(self, case_id: str) -> bool:
        return self.cases.pop(case_id, None) is not None

    async def duplicate_case(
        self, case_id: str, user_id: str | None = None
    ) -> dict[str, Any] | None:
        case = self.cases.get(case_id)
        if not case:
            return None
        return await self.create_case(
            organization_id=case["organizationId"],
            user_id=user_id or case["createdById"],
            title=f"Copy of {case['title']}",
            description=case.get("description"),
            priority=case.get("priority", "MEDIUM"),
            tags=list(case.get("tags") or []),
            is_private=case.get("isPrivate", False),
        )

    async def list_case_investigations(self, case_id: str) -> list[dict[str, Any]]:
        return [
            i for i in self.investigations.values() if i["caseId"] == case_id
        ]

    async def list_investigations(
        self,
        organization_id: str,
        case_id: str | None = None,
        page: int = 1,
        limit: int = 20,
    ) -> tuple[list[dict[str, Any]], int]:
        items = [
            i
            for i in self.investigations.values()
            if i["organizationId"] == organization_id
            and (case_id is None or i["caseId"] == case_id)
        ]
        items.sort(key=lambda x: x["createdAt"], reverse=True)
        total = len(items)
        start = (page - 1) * limit
        return items[start : start + limit], total

    async def create_investigation(self, **kwargs: Any) -> dict[str, Any]:
        detected = kwargs.get("target_type") or detect_target_type(kwargs["target"]).value
        normalized = normalize_target(kwargs["target"], detect_target_type(kwargs["target"]))
        inv_id = str(uuid4())
        now = datetime.now(timezone.utc).isoformat()
        investigation = {
            "id": inv_id,
            "organizationId": kwargs["organization_id"],
            "caseId": kwargs["case_id"],
            "target": kwargs["target"],
            "targetType": detected,
            "normalizedTarget": normalized,
            "status": "QUEUED",
            "riskLevel": "INFO",
            "riskScore": 0,
            "summary": None,
            "startedAt": None,
            "completedAt": None,
            "createdById": kwargs["user_id"],
            "createdAt": now,
            "updatedAt": now,
            "evidenceCount": 0,
        }
        self.investigations[inv_id] = investigation
        self.evidence[inv_id] = []
        if kwargs["case_id"] in self.cases:
            self.cases[kwargs["case_id"]]["investigationCount"] = (
                self.cases[kwargs["case_id"]].get("investigationCount", 0) + 1
            )
        return investigation

    async def get_investigation(self, investigation_id: str) -> dict[str, Any] | None:
        inv = self.investigations.get(investigation_id)
        if inv:
            inv["evidenceCount"] = len(self.evidence.get(investigation_id, []))
        return inv

    async def update_investigation(
        self, investigation_id: str, **updates: Any
    ) -> dict[str, Any] | None:
        inv = self.investigations.get(investigation_id)
        if not inv:
            return None
        inv.update(updates)
        inv["updatedAt"] = datetime.now(timezone.utc).isoformat()
        return inv

    async def delete_investigation(self, investigation_id: str) -> bool:
        return self.investigations.pop(investigation_id, None) is not None

    async def add_evidence(
        self, investigation_id: str, items: list[dict[str, Any]]
    ) -> None:
        if investigation_id not in self.evidence:
            self.evidence[investigation_id] = []
        for item in items:
            self.evidence[investigation_id].append(
                {
                    "id": item.get("id") or str(uuid4()),
                    "investigationId": investigation_id,
                    **item,
                }
            )
        if investigation_id in self.investigations:
            self.investigations[investigation_id]["evidenceCount"] = len(
                self.evidence[investigation_id]
            )

    async def get_evidence(self, investigation_id: str) -> list[dict[str, Any]]:
        return self.evidence.get(investigation_id, [])

    async def get_evidence_item(self, evidence_id: str) -> dict[str, Any] | None:
        for items in self.evidence.values():
            for item in items:
                if item["id"] == evidence_id:
                    return item
        return None

    async def delete_evidence(self, evidence_id: str) -> bool:
        for inv_id, items in self.evidence.items():
            for index, item in enumerate(items):
                if item["id"] == evidence_id:
                    items.pop(index)
                    self.investigations[inv_id]["evidenceCount"] = len(items)
                    return True
        return False

    async def list_all_evidence(self, organization_id: str) -> list[dict[str, Any]]:
        results: list[dict[str, Any]] = []
        for inv_id, items in self.evidence.items():
            inv = self.investigations.get(inv_id)
            if inv and inv["organizationId"] == organization_id:
                results.extend(items)
        return results

    async def investigation_timeline(self, investigation_id: str) -> list[dict[str, Any]]:
        inv = self.investigations.get(investigation_id)
        if not inv:
            return []
        return [
            {"id": investigation_id, "type": "created", "timestamp": inv["createdAt"]},
            *[
                {"id": item["id"], "type": item.get("type"), "timestamp": item.get("collectedAt")}
                for item in self.evidence.get(investigation_id, [])
            ],
        ]

    async def investigation_progress(self, investigation_id: str) -> dict[str, Any] | None:
        inv = self.investigations.get(investigation_id)
        if not inv:
            return None
        total_collectors = 4
        collected = len(self.evidence.get(investigation_id, []))
        return {
            "id": investigation_id,
            "status": inv["status"],
            "progress": min(100, int((collected / max(total_collectors, 1)) * 100)),
            "evidenceCount": collected,
        }

    async def dashboard_stats(self, organization_id: str) -> dict[str, Any]:
        cases = [c for c in self.cases.values() if c["organizationId"] == organization_id]
        investigations = [
            i for i in self.investigations.values() if i["organizationId"] == organization_id
        ]
        active = [i for i in investigations if i["status"] in ("RUNNING", "QUEUED")]
        high_risk = [i for i in investigations if i["riskLevel"] in ("HIGH", "CRITICAL")]
        total_evidence = sum(len(v) for k, v in self.evidence.items())
        return {
            "totalCases": len(cases),
            "activeInvestigations": len(active),
            "evidenceCollected": total_evidence,
            "highRiskTargets": len(high_risk),
            "recentInvestigations": sorted(
                investigations, key=lambda x: x["createdAt"], reverse=True
            )[:5],
        }

    async def list_users(self, organization_id: str) -> list[dict[str, Any]]:
        return [{"id": "user_default", "organizationId": organization_id, "role": "OWNER"}]

    async def list_organizations(self, organization_id: str) -> list[dict[str, Any]]:
        return [{"id": organization_id, "name": "Default Organization", "slug": "default"}]

    async def organization_members(self, organization_id: str) -> list[dict[str, Any]]:
        return [{"id": "user_default", "organizationId": organization_id, "role": "OWNER"}]

    async def count_cases(self, organization_id: str) -> int:
        return len([c for c in self.cases.values() if c["organizationId"] == organization_id])

    async def count_investigations(self, organization_id: str) -> int:
        return len(
            [i for i in self.investigations.values() if i["organizationId"] == organization_id]
        )


store = InMemoryStore()
