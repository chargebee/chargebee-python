from dataclasses import dataclass
from chargebee.model import Model
from typing import Dict, List, Any
from chargebee.response import Response


@dataclass
class ScheduledCreditRateResponse(Model):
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
    updated_at: int = None
    note: str = None
    created_by: str = None
    created_at: int = None
    updated_by: str = None


@dataclass
class ScheduledOverrideResponse(Model):
    raw_data: Dict[Any, Any] = None
    id: str = None
    metered_feature_id: str = None
    credit_unit_id: str = None
    unit: str = None
    conversion_model: str = None
    package_size: float = None
    credit_cost: float = None
    effective_from: int = None
    version: int = None
    updated_at: int = None
    note: str = None
    created_by: str = None
    created_at: int = None
    updated_by: str = None
    deleted: bool = None
    subscription_id: str = None
    credit_rate_version: int = None


@dataclass
class SubscriptionCreditRateResponse(Model):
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
    subscription_id: str = None
    is_overridden: bool = None
    credit_rate_version: int = None
    version_status: str = None
    scheduled_credit_rate: ScheduledCreditRateResponse = None
    scheduled_override: ScheduledOverrideResponse = None


@dataclass
class ListSubscriptionCreditRatesForSubscriptionSubscriptionCreditRateResponse:
    subscription_credit_rate: SubscriptionCreditRateResponse


@dataclass
class ListSubscriptionCreditRatesForSubscriptionResponse(Response):
    list: List[ListSubscriptionCreditRatesForSubscriptionSubscriptionCreditRateResponse]
    next_offset: str = None
