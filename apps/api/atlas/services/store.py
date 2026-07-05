from datetime import datetime, timezone
from typing import Any
from uuid import uuid4

from atlas.utils.target import detect_target_type, normalize_target


class InMemoryStore:
    """Development store — replace with Supabase/Prisma in production."""

    def __init__(self) -> None:
        self.cases: dict[str, dict[str, Any]] = {}
        self.investigations: dict[str, dict[str, Any]] = {}
        self.evidence: dict[str, list[dict[str, Any]]] = {}

    def create_case(
        self,
        organization_id: str,
        user_id: str,
        title: str,
        description: str | None = None,
        priority: str = "MEDIUM",
        tags: list[str] | None = None,
        is_private: bool = False,
    ) -> dict[str, Any]:
        case_id = f"case_{uuid4().hex[:12]}"
        now = datetime.now(timezone.utc).isoformat()
        case = {
            "id": case_id,
            "organizationId": organization_id,
            "title": title,
            "description": description,
            "status": "OPEN",
            "priority": priority,
            "tags": tags or [],
            "isPrivate": is_private,
            "createdById": user_id,
            "assignedToId": None,
            "createdAt": now,
            "updatedAt": now,
            "closedAt": None,
            "investigationCount": 0,
        }
        self.cases[case_id] = case
        return case

    def list_cases(
        self, organization_id: str, page: int = 1, limit: int = 20
    ) -> tuple[list[dict[str, Any]], int]:
        items = [
            c for c in self.cases.values() if c["organizationId"] == organization_id
        ]
        items.sort(key=lambda x: x["createdAt"], reverse=True)
        total = len(items)
        start = (page - 1) * limit
        return items[start : start + limit], total

    def get_case(self, case_id: str) -> dict[str, Any] | None:
        return self.cases.get(case_id)

    def create_investigation(
        self,
        organization_id: str,
        case_id: str,
        user_id: str,
        target: str,
        target_type: str | None = None,
    ) -> dict[str, Any]:
        detected = target_type or detect_target_type(target).value
        normalized = normalize_target(target, detect_target_type(target))
        inv_id = f"inv_{uuid4().hex[:12]}"
        now = datetime.now(timezone.utc).isoformat()

        investigation = {
            "id": inv_id,
            "organizationId": organization_id,
            "caseId": case_id,
            "target": target,
            "targetType": detected,
            "normalizedTarget": normalized,
            "status": "QUEUED",
            "riskLevel": "INFO",
            "riskScore": 0,
            "summary": None,
            "startedAt": None,
            "completedAt": None,
            "createdById": user_id,
            "createdAt": now,
            "updatedAt": now,
            "evidenceCount": 0,
        }
        self.investigations[inv_id] = investigation
        self.evidence[inv_id] = []

        if case_id in self.cases:
            self.cases[case_id]["investigationCount"] = (
                self.cases[case_id].get("investigationCount", 0) + 1
            )

        return investigation

    def update_investigation(
        self, investigation_id: str, **updates: Any
    ) -> dict[str, Any] | None:
        inv = self.investigations.get(investigation_id)
        if not inv:
            return None
        inv.update(updates)
        inv["updatedAt"] = datetime.now(timezone.utc).isoformat()
        return inv

    def get_investigation(self, investigation_id: str) -> dict[str, Any] | None:
        inv = self.investigations.get(investigation_id)
        if inv:
            inv["evidenceCount"] = len(self.evidence.get(investigation_id, []))
        return inv

    def list_investigations(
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

    def add_evidence(
        self, investigation_id: str, items: list[dict[str, Any]]
    ) -> None:
        if investigation_id not in self.evidence:
            self.evidence[investigation_id] = []
        self.evidence[investigation_id].extend(items)
        if investigation_id in self.investigations:
            self.investigations[investigation_id]["evidenceCount"] = len(
                self.evidence[investigation_id]
            )

    def get_evidence(self, investigation_id: str) -> list[dict[str, Any]]:
        return self.evidence.get(investigation_id, [])

    def dashboard_stats(self, organization_id: str) -> dict[str, Any]:
        cases = [
            c for c in self.cases.values() if c["organizationId"] == organization_id
        ]
        investigations = [
            i
            for i in self.investigations.values()
            if i["organizationId"] == organization_id
        ]
        active = [i for i in investigations if i["status"] in ("RUNNING", "QUEUED")]
        high_risk = [
            i
            for i in investigations
            if i["riskLevel"] in ("HIGH", "CRITICAL")
        ]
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


store = InMemoryStore()
