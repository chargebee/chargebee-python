from dataclasses import dataclass
from chargebee.model import Model
from typing import Dict, List, Any
from chargebee.models import allowed_value, item


@dataclass
class CriteriaValueSchemaResponse(Model):
    raw_data: Dict[Any, Any] = None
    type: str = None
    min_value: int = None
    max_value: int = None
    min_chars: int = None
    max_chars: int = None
    min_size: int = None
    max_size: int = None
    allowed_values: List["allowed_value.AllowedValueResponse"] = None
    items: "item.ItemResponse" = None
