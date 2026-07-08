from __future__ import annotations

from fastapi import APIRouter

from atlas.api.routes import (
	admin,
	ai,
	auth,
	cases,
	dashboard,
	audit,
	evidence,
	health,
	export,
	graph,
	investigations,
	infrastructure,
	monitoring,
	notifications,
	organizations,
	osint,
	providers,
	projectdiscovery,
	reports,
	search,
	settings,
	targets,
	threatintel,
	timeline,
	users,
	workspaces,
)

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(health.router)
api_router.include_router(auth.router)
api_router.include_router(organizations.router)
api_router.include_router(users.router)
api_router.include_router(cases.router)
api_router.include_router(investigations.router)
api_router.include_router(dashboard.router)
api_router.include_router(workspaces.router)
api_router.include_router(graph.router)
api_router.include_router(timeline.router)
api_router.include_router(evidence.router)
api_router.include_router(reports.router)
api_router.include_router(monitoring.router)
api_router.include_router(threatintel.router)
api_router.include_router(osint.router)
api_router.include_router(infrastructure.router)
api_router.include_router(projectdiscovery.router)
api_router.include_router(targets.router)
api_router.include_router(search.router)
api_router.include_router(ai.router)
api_router.include_router(providers.router)
api_router.include_router(audit.router)
api_router.include_router(notifications.router)
api_router.include_router(export.router)
api_router.include_router(settings.router)
api_router.include_router(admin.router)
