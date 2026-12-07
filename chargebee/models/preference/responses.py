from dataclasses import dataclass
from chargebee.model import Model
from typing import Dict, List, Any
from chargebee.response import Response


@dataclass
class CriteriaResponse(Model):
    raw_data: Dict[Any, Any] = None
    operand: str = None
    operator: str = None
    values: List[str] = None


@dataclass
class PreferenceResponse(Model):
    raw_data: Dict[Any, Any] = None
    id: str = None
    preference_group: str = None
    value: str = None
    level: int = None
    criteria: List[CriteriaResponse] = None
    allow_override_in_interface: bool = None
    allow_override_in_api: bool = None
    modified_at: int = None


@dataclass
class ListPreferenceResponse:
    preference: PreferenceResponse


@dataclass
class ListResponse(Response):
    list: List[ListPreferenceResponse]
    next_offset: str = None


@dataclass
class UpsertPreferenceResponse:
    preference: PreferenceResponse


@dataclass
class UpsertResponse(Response):
    is_idempotency_replayed: bool
    list: List[UpsertPreferenceResponse]
