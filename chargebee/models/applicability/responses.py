from dataclasses import dataclass
from chargebee.model import Model
from typing import Dict, List, Any


@dataclass
class ApplicabilityResponse(Model):
    raw_data: Dict[Any, Any] = None
    preference: str = None
    operator: str = None
    values: List[str] = None
