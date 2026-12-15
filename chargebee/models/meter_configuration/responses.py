from dataclasses import dataclass
from chargebee.model import Model
from typing import Dict, List, Any
from chargebee.response import Response


@dataclass
class MeterConfigurationResponse(Model):
    raw_data: Dict[Any, Any] = None
    name: str = None
    created_at: int = None
    updated_at: int = None
    value: Dict[Any, Any] = None


@dataclass
class MeterConfigurationsForMeteredFeatureMeterConfigurationResponse:
    meter_configuration: MeterConfigurationResponse


@dataclass
class MeterConfigurationsForMeteredFeatureResponse(Response):
    list: List[MeterConfigurationsForMeteredFeatureMeterConfigurationResponse]
    next_offset: str = None


@dataclass
class UpsertMeterConfigurationsResponse(Response):
    is_idempotency_replayed: bool
    meter_configuration: MeterConfigurationResponse


@dataclass
class RemoveMeterConfigurationsResponse(Response):
    is_idempotency_replayed: bool
    meter_configuration: MeterConfigurationResponse
