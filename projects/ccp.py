from common import Contact, Service, ServiceGroup, ServiceType

projectname_friendly = "Clinical Communication Platform"

contact = Contact("CCP Support", "support-ccp@dkfz-heidelberg.de",
                  wiki="https://wiki.verbis.dkfz.de/display/CCPIT/Zentrale+CCP+Ansprechpartner*innen")

services = [
    Service(ServiceGroup.PSEUDONYMIZATION, "Zentraler Kontrollnummernerzeuger", "https://dktk-kne.kgu.de", ServiceType.CENTRAL),
    Service(ServiceGroup.PSEUDONYMIZATION, "Zentrale Patientenliste", "https://patientlist.ccp-it.dktk.dkfz.de", ServiceType.CENTRAL),
    Service(ServiceGroup.SEARCH, "Zentrale Suche", "https://centralsearch.ccp-it.dktk.dkfz.de", ServiceType.CENTRAL),
    Service(ServiceGroup.SEARCH, "Dezentrale Suche", "https://decentralsearch.ccp-it.dktk.dkfz.de", ServiceType.CENTRAL),
    Service(ServiceGroup.OPERATIONS, "Deployment-Server", "https://deployment.ccp-it.dktk.dkfz.de", ServiceType.CENTRAL),
    Service(ServiceGroup.OPERATIONS, "Zentrales Monitoring", "https://monitoring.verbis.dkfz.de/icingaweb2/dashboard", ServiceType.CENTRAL),
    Service(ServiceGroup.OPERATIONS, "Reverse Proxy (Traefik)", "https://<THISHOST>/dashboard/", ServiceType.BRIDGEHEAD),
    Service(ServiceGroup.PERSISTENCE, "FHIR-Server (Blaze)", "https://<THISHOST>/ccp-localdatamanagement/fhir", ServiceType.BRIDGEHEAD)
]
