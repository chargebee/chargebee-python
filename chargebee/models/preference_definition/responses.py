from dataclasses import dataclass
from chargebee.model import Model
from typing import Dict, List, Any
from chargebee.response import Response
from chargebee.models import applicability, value_schema, criteria_schema


@dataclass
class PreferenceDefinitionResponse(Model):
    raw_data: Dict[Any, Any] = None
    id: str = None
    preference_group: str = None
    main_group: str = None
    sub_group: str = None
    description: str = None
    doc_link: str = None
    access_mode: str = None
    overridable_in_interface: bool = None
    overridable_in_api: bool = None
    applicability_operator: str = None
    is_namespace: bool = None
    key_internal_name: str = None
    applicability: List["applicability.ApplicabilityResponse"] = None
    value_schema: "value_schema.ValueSchemaResponse" = None
    criteria_schema: List["criteria_schema.CriteriaSchemaResponse"] = None


@dataclass
class ListDefinitionsPreferenceDefinitionResponse:
    preference_definition: PreferenceDefinitionResponse


@dataclass
class ListDefinitionsResponse(Response):
    list: List[ListDefinitionsPreferenceDefinitionResponse]
    next_offset: str = None
