from dataclasses import dataclass
from chargebee.model import Model
from typing import Dict, List, Any
from chargebee.models import value_schema


@dataclass
class CriteriaSchemaResponse(Model):
    raw_data: Dict[Any, Any] = None
    operand: str = None
    allowed_operator: List[str] = None
    value_schema: "criteria_value_schema.CriteriaValueSchemaResponse" = None
