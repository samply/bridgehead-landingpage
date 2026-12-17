from dataclasses import dataclass
from enum import Enum
from typing import Optional


class ServiceType(Enum):
    CENTRAL = 1
    BRIDGEHEAD = 2


class ServiceGroup(Enum):
    PSEUDONYMIZATION = 1
    SEARCH = 2
    PERSISTENCE = 3
    OPERATIONS = 4
    NEGOTIATION = 5


@dataclass
class Service:
    group: ServiceGroup
    name: str
    url: str
    type: ServiceType


@dataclass
class Contact:
    label: str
    email: str
    wiki: Optional[str] = None
