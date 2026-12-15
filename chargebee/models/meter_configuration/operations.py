from .responses import *
from chargebee import request, environment
from typing import TypedDict, Required, NotRequired, Dict, List, Any, cast
from enum import Enum


@dataclass
class MeterConfiguration:
    env: environment.Environment

    class Name(Enum):
        USAGE_PDF_BREAKDOWN = "usage_pdf_breakdown"

        def __str__(self):
            return self.value

    class UpsertMeterConfigurationsMeterConfigurationParams(TypedDict):
        name: Required["MeterConfiguration.Name"]
        value: Required[Dict[Any, Any]]

    class RemoveMeterConfigurationsMeterConfigurationParams(TypedDict):
        name: Required["MeterConfiguration.Name"]

    class MeterConfigurationsForMeteredFeatureParams(TypedDict):
        limit: NotRequired[int]
        offset: NotRequired[str]

    class UpsertMeterConfigurationsParams(TypedDict):
        meter_configurations: NotRequired[
            List["MeterConfiguration.UpsertMeterConfigurationsMeterConfigurationParams"]
        ]

    class RemoveMeterConfigurationsParams(TypedDict):
        meter_configurations: NotRequired[
            List["MeterConfiguration.RemoveMeterConfigurationsMeterConfigurationParams"]
        ]

    def meter_configurations_for_metered_feature(
        self,
        id,
        params: MeterConfigurationsForMeteredFeatureParams = None,
        headers=None,
    ) -> MeterConfigurationsForMeteredFeatureResponse:
        jsonKeys = {}
        options = {}
        return request.send(
            "get",
            request.uri_path("metered_features", id, "meter_configurations"),
            self.env,
            cast(Dict[Any, Any], params),
            headers,
            MeterConfigurationsForMeteredFeatureResponse,
            None,
            False,
            jsonKeys,
            options,
            resource="meterConfiguration",
            operation="meterConfigurationsForMeteredFeature",
        )

    def upsert_meter_configurations(
        self, id, params: UpsertMeterConfigurationsParams, headers=None
    ) -> UpsertMeterConfigurationsResponse:
        jsonKeys = {
            "value": 1,
        }
        options = {
            "isIdempotent": True,
        }
        return request.send(
            "post",
            request.uri_path("metered_features", id, "meter_configurations"),
            self.env,
            cast(Dict[Any, Any], params),
            headers,
            UpsertMeterConfigurationsResponse,
            None,
            False,
            jsonKeys,
            options,
            resource="meterConfiguration",
            operation="upsertMeterConfigurations",
        )

    def remove_meter_configurations(
        self, id, params: RemoveMeterConfigurationsParams, headers=None
    ) -> RemoveMeterConfigurationsResponse:
        jsonKeys = {}
        options = {
            "isIdempotent": True,
        }
        return request.send(
            "post",
            request.uri_path("metered_features", id, "meter_configurations/remove"),
            self.env,
            cast(Dict[Any, Any], params),
            headers,
            RemoveMeterConfigurationsResponse,
            None,
            False,
            jsonKeys,
            options,
            resource="meterConfiguration",
            operation="removeMeterConfigurations",
        )
