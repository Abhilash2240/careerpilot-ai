from app.core.company_registry import DISCOVERY_SOURCES

from app.services.discovery.greenhouse import (
    GreenhouseDiscoveryService,
)

from app.services.discovery.lever import (
    LeverDiscoveryService,
)

# Future imports
# from app.services.discovery.ashby import AshbyDiscoveryService
# from app.services.discovery.workday import WorkdayDiscoveryService
# from app.services.discovery.wellfound import WellfoundDiscoveryService


class DiscoveryManager:

    SERVICE_MAP = {
        "greenhouse": GreenhouseDiscoveryService,
        "lever": LeverDiscoveryService,

        # Future platforms
        # "ashby": AshbyDiscoveryService,
        # "workday": WorkdayDiscoveryService,
        # "wellfound": WellfoundDiscoveryService,
    }

    def get_services(self):

        services = []

        for platform, companies in DISCOVERY_SOURCES.items():

            service_class = self.SERVICE_MAP.get(platform)

            if service_class is None:
                continue

            for company in companies:
                services.append(
                    service_class(company)
                )

        return services