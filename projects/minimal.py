from common import Contact, Service, ServiceGroup, ServiceType

projectname_friendly = "Minimal"

contact = Contact("Minimal Support", "verbis-support@dkfz-heidelberg.de")

services = [
    Service(ServiceGroup.OPERATIONS, "Reverse Proxy (Traefik)", "https://<THISHOST>/dashboard/",
            ServiceType.BRIDGEHEAD),
]
