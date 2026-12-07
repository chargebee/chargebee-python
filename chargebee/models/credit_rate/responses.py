from dataclasses import dataclass
from chargebee.model import Model
from typing import Dict, List, Any
from chargebee.response import Response
from chargebee.models import credit_rate_override


@dataclass
class CreditRateResponse(Model):
    raw_data: Dict[Any, Any] = None
    id: str = None
    metered_feature_id: str = None
    credit_unit_id: str = None
    unit: str = None
    status: str = None
    conversion_model: str = None
    package_size: float = None
    credit_cost: float = None
    change_option: str = None
    effective_from: int = None
    effective_to: int = None
    version: int = None
    resource_version: int = None
    updated_at: int = None
    note: str = None
    created_by: str = None
    created_at: int = None
    updated_by: str = None


@dataclass
class CreateCreditRateResponse(Response):
    is_idempotency_replayed: bool
    credit_rate: CreditRateResponse


@dataclass
class UpdateCreditRateResponse(Response):
    is_idempotency_replayed: bool
    credit_rate: CreditRateResponse


@dataclass
class RetrieveCreditRateResponse(Response):
    credit_rate: CreditRateResponse


@dataclass
class SetCreditRateOverrideResponse(Response):
    is_idempotency_replayed: bool
    credit_rate_override: "credit_rate_override.CreditRateOverrideResponse"


@dataclass
class RetrieveCreditRateOverrideResponse(Response):
    credit_rate_override: "credit_rate_override.CreditRateOverrideResponse"


@dataclass
class RemoveCreditRateOverrideResponse(Response):
    is_idempotency_replayed: bool
    credit_rate_override: "credit_rate_override.CreditRateOverrideResponse"


@dataclass
class ListCreditRateVersionsForMeteredFeatureCreditRateResponse:
    credit_rate: CreditRateResponse


@dataclass
class ListCreditRateVersionsForMeteredFeatureResponse(Response):
    list: List[ListCreditRateVersionsForMeteredFeatureCreditRateResponse]
    next_offset: str = None
