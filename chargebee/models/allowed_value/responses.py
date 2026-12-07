from dataclasses import dataclass
from chargebee.model import Model
from typing import Dict, List, Any


@dataclass
class AllowedValueResponse(Model):
    raw_data: Dict[Any, Any] = None
    value: str = None
    description: str = None
