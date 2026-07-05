from __future__ import annotations

from atlas.modules.intelligence.plugins.enterprise.admin_panel import AdminPanelModule
from atlas.modules.intelligence.plugins.enterprise.ai_copilot import AICopilotModule
from atlas.modules.intelligence.plugins.enterprise.ai_risk_engine import AIRiskEngineModule
from atlas.modules.intelligence.plugins.enterprise.api_health import APIHealthEngineModule
from atlas.modules.intelligence.plugins.enterprise.api_quota_manager import APIQuotaManagerModule
from atlas.modules.intelligence.plugins.enterprise.audit_center import AuditCenterModule
from atlas.modules.intelligence.plugins.enterprise.backup_engine import BackupEngineModule
from atlas.modules.intelligence.plugins.enterprise.bulk_investigation import BulkInvestigationModule
from atlas.modules.intelligence.plugins.enterprise.cicd import CICDModule
from atlas.modules.intelligence.plugins.enterprise.collaboration import CollaborationModule
from atlas.modules.intelligence.plugins.enterprise.dashboard_analytics import DashboardAnalyticsModule
from atlas.modules.intelligence.plugins.enterprise.deployment import DeploymentModule
from atlas.modules.intelligence.plugins.enterprise.documentation import DocumentationModule
from atlas.modules.intelligence.plugins.enterprise.evidence_chain import EvidenceChainModule
from atlas.modules.intelligence.plugins.enterprise.executive_reports import ExecutiveReportsModule
from atlas.modules.intelligence.plugins.enterprise.feature_flags import FeatureFlagsModule
from atlas.modules.intelligence.plugins.enterprise.global_search import GlobalSearchModule
from atlas.modules.intelligence.plugins.enterprise.live_monitoring import LiveMonitoringModule
from atlas.modules.intelligence.plugins.enterprise.misp_opencti import MispOpenCTIModule
from atlas.modules.intelligence.plugins.enterprise.multi_source_correlation import MultiSourceCorrelationModule
from atlas.modules.intelligence.plugins.enterprise.notifications import NotificationsModule
from atlas.modules.intelligence.plugins.enterprise.observability import ObservabilityModule
from atlas.modules.intelligence.plugins.enterprise.organization_management import OrganizationManagementModule
from atlas.modules.intelligence.plugins.enterprise.performance_engine import PerformanceEngineModule
from atlas.modules.intelligence.plugins.enterprise.playbook_engine import PlaybookEngineModule
from atlas.modules.intelligence.plugins.enterprise.projectdiscovery_pipeline import ProjectDiscoveryPipelineModule
from atlas.modules.intelligence.plugins.enterprise.scheduler import SchedulerModule
from atlas.modules.intelligence.plugins.enterprise.security_engine import SecurityEngineModule
from atlas.modules.intelligence.plugins.enterprise.siem_connectors import SIEMConnectorsModule
from atlas.modules.intelligence.plugins.enterprise.settings import SettingsModule
from atlas.modules.intelligence.plugins.enterprise.stix_taxii import STIXTaxiiModule
from atlas.modules.intelligence.plugins.enterprise.testing import TestingModule
from atlas.modules.intelligence.plugins.enterprise.threat_actor_attribution import ThreatActorAttributionModule
from atlas.modules.intelligence.plugins.enterprise.threat_enrichment import ThreatEnrichmentModule
from atlas.modules.intelligence.plugins.enterprise.timeline_engine import TimelineEngineModule
from atlas.modules.intelligence.plugins.enterprise.vector_search import VectorSearchModule
from atlas.modules.intelligence.plugins.enterprise.workspaces import WorkspacesModule
from atlas.modules.intelligence.plugins.website.asn_lookup import ASNLookupModule
from atlas.modules.intelligence.plugins.website.banner_grabbing import BannerGrabbingModule
from atlas.modules.intelligence.plugins.website.cdn_detection import CDNDetectionModule
from atlas.modules.intelligence.plugins.website.cookies import CookieAnalyzerModule
from atlas.modules.intelligence.plugins.website.dns import DNSModule
from atlas.modules.intelligence.plugins.website.geolocation import GeoLocationModule
from atlas.modules.intelligence.plugins.website.headers import HTTPHeadersModule
from atlas.modules.intelligence.plugins.website.hosting_provider import HostingProviderModule
from atlas.modules.intelligence.plugins.website.origin_ip_discovery import OriginIPDiscoveryModule
from atlas.modules.intelligence.plugins.website.port_discovery import PortDiscoveryModule
from atlas.modules.intelligence.plugins.website.rdap import RDAPModule
from atlas.modules.intelligence.plugins.website.reverse_asn import ReverseASNModule
from atlas.modules.intelligence.plugins.website.reverse_ip import ReverseIPModule
from atlas.modules.intelligence.plugins.website.reverse_whois import ReverseWHOISModule
from atlas.modules.intelligence.plugins.website.service_detection import ServiceDetectionModule
from atlas.modules.intelligence.plugins.website.security_headers import SecurityHeadersModule
from atlas.modules.intelligence.plugins.website.ssl import SSLModule
from atlas.modules.intelligence.plugins.website.waf_detection import WAFDetectionModule
from atlas.modules.intelligence.plugins.website.whois import WHOISModule
from atlas.modules.intelligence.target import TargetNormalizer


class IntelligenceModuleRegistry:
    def __init__(self) -> None:
        self._modules = {
            TargetNormalizer.id: TargetNormalizer(),
            WHOISModule.id: WHOISModule(),
            RDAPModule.id: RDAPModule(),
            ReverseWHOISModule.id: ReverseWHOISModule(),
            DNSModule.id: DNSModule(),
            SSLModule.id: SSLModule(),
            HTTPHeadersModule.id: HTTPHeadersModule(),
            SecurityHeadersModule.id: SecurityHeadersModule(),
            CookieAnalyzerModule.id: CookieAnalyzerModule(),
            ReverseIPModule.id: ReverseIPModule(),
            ASNLookupModule.id: ASNLookupModule(),
            ReverseASNModule.id: ReverseASNModule(),
            GeoLocationModule.id: GeoLocationModule(),
            HostingProviderModule.id: HostingProviderModule(),
            CDNDetectionModule.id: CDNDetectionModule(),
            WAFDetectionModule.id: WAFDetectionModule(),
            OriginIPDiscoveryModule.id: OriginIPDiscoveryModule(),
            PortDiscoveryModule.id: PortDiscoveryModule(),
            ServiceDetectionModule.id: ServiceDetectionModule(),
            BannerGrabbingModule.id: BannerGrabbingModule(),
            AICopilotModule.id: AICopilotModule(),
            MultiSourceCorrelationModule.id: MultiSourceCorrelationModule(),
            ThreatEnrichmentModule.id: ThreatEnrichmentModule(),
            ThreatActorAttributionModule.id: ThreatActorAttributionModule(),
            ProjectDiscoveryPipelineModule.id: ProjectDiscoveryPipelineModule(),
            BulkInvestigationModule.id: BulkInvestigationModule(),
            SchedulerModule.id: SchedulerModule(),
            PlaybookEngineModule.id: PlaybookEngineModule(),
            APIQuotaManagerModule.id: APIQuotaManagerModule(),
            APIHealthEngineModule.id: APIHealthEngineModule(),
            VectorSearchModule.id: VectorSearchModule(),
            GlobalSearchModule.id: GlobalSearchModule(),
            OrganizationManagementModule.id: OrganizationManagementModule(),
            WorkspacesModule.id: WorkspacesModule(),
            CollaborationModule.id: CollaborationModule(),
            NotificationsModule.id: NotificationsModule(),
            SIEMConnectorsModule.id: SIEMConnectorsModule(),
            STIXTaxiiModule.id: STIXTaxiiModule(),
            MispOpenCTIModule.id: MispOpenCTIModule(),
            AIRiskEngineModule.id: AIRiskEngineModule(),
            ExecutiveReportsModule.id: ExecutiveReportsModule(),
            TimelineEngineModule.id: TimelineEngineModule(),
            EvidenceChainModule.id: EvidenceChainModule(),
            DashboardAnalyticsModule.id: DashboardAnalyticsModule(),
            LiveMonitoringModule.id: LiveMonitoringModule(),
            ObservabilityModule.id: ObservabilityModule(),
            PerformanceEngineModule.id: PerformanceEngineModule(),
            SecurityEngineModule.id: SecurityEngineModule(),
            BackupEngineModule.id: BackupEngineModule(),
            CICDModule.id: CICDModule(),
            TestingModule.id: TestingModule(),
            DocumentationModule.id: DocumentationModule(),
            AdminPanelModule.id: AdminPanelModule(),
            SettingsModule.id: SettingsModule(),
            AuditCenterModule.id: AuditCenterModule(),
            FeatureFlagsModule.id: FeatureFlagsModule(),
            DeploymentModule.id: DeploymentModule(),
        }

    def list_modules(self):
        return list(self._modules.values())

    def get(self, module_id: str):
        return self._modules.get(module_id)


module_registry = IntelligenceModuleRegistry()
