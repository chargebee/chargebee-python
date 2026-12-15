from .responses import *
from chargebee import request, environment
from typing import TypedDict, Required, NotRequired, Dict, List, Any, cast
from enum import Enum


@dataclass
class CreditRateOverride:
    env: environment.Environment

    class ConversionModel(Enum):
        UNIT = "unit"
        PACKAGE = "package"

        def __str__(self):
            return self.value

    class VersionStatus(Enum):
        SCHEDULED = "scheduled"
        CURRENT = "current"
        SUPERSEDED = "superseded"

        def __str__(self):
            return self.value

    class ScheduledOverrideConversionModel(Enum):
        UNIT = "unit"
        PACKAGE = "package"

        def __str__(self):
            return self.value

    class ScheduledOverride(TypedDict):
        id: Required[str]
        metered_feature_id: Required[str]
        credit_unit_id: Required[str]
        unit: NotRequired[str]
        conversion_model: NotRequired[
            "CreditRateOverride.ScheduledOverrideConversionModel"
        ]
        package_size: NotRequired[float]
        credit_cost: NotRequired[float]
        effective_from: NotRequired[int]
        version: NotRequired[int]
        updated_at: NotRequired[int]
        note: NotRequired[str]
        created_by: NotRequired[str]
        created_at: NotRequired[int]
        updated_by: NotRequired[str]
        deleted: NotRequired[bool]
        subscription_id: Required[str]
        credit_rate_version: NotRequired[int]

    class SetCreditRateOverrideParams(TypedDict):
        subscription_id: Required[str]
        conversion_model: Required["CreditRateOverride.ConversionModel"]
        package_size: NotRequired[float]
        credit_cost: Required[float]
        effective_from: NotRequired[int]
        note: NotRequired[str]

    class RetrieveCreditRateOverrideParams(TypedDict):
        subscription_id: Required[str]

    class RemoveCreditRateOverrideParams(TypedDict):
        subscription_id: Required[str]
        note: NotRequired[str]

    class CancelScheduledCreditRateOverrideChangeParams(TypedDict):
        subscription_id: Required[str]
        version: Required[int]

    def set_credit_rate_override(
        self, id, params: SetCreditRateOverrideParams, headers=None
    ) -> SetCreditRateOverrideResponse:
        jsonKeys = {}
        options = {
            "isIdempotent": True,
        }
        return request.send(
            "post",
            request.uri_path("metered_features", id, "set_credit_rate_override"),
            self.env,
            cast(Dict[Any, Any], params),
            headers,
            SetCreditRateOverrideResponse,
            None,
            False,
            jsonKeys,
            options,
            resource="creditRateOverride",
            operation="setCreditRateOverride",
        )

    def retrieve_credit_rate_override(
        self, id, params: RetrieveCreditRateOverrideParams, headers=None
    ) -> RetrieveCreditRateOverrideResponse:
        jsonKeys = {}
        options = {}
        return request.send(
            "get",
            request.uri_path("metered_features", id, "credit_rate_override"),
            self.env,
            cast(Dict[Any, Any], params),
            headers,
            RetrieveCreditRateOverrideResponse,
            None,
            False,
            jsonKeys,
            options,
            resource="creditRateOverride",
            operation="retrieveCreditRateOverride",
        )

    def remove_credit_rate_override(
        self, id, params: RemoveCreditRateOverrideParams, headers=None
    ) -> RemoveCreditRateOverrideResponse:
        jsonKeys = {}
        options = {
            "isIdempotent": True,
        }
        return request.send(
            "post",
            request.uri_path("metered_features", id, "remove_credit_rate_override"),
            self.env,
            cast(Dict[Any, Any], params),
            headers,
            RemoveCreditRateOverrideResponse,
            None,
            False,
            jsonKeys,
            options,
            resource="creditRateOverride",
            operation="removeCreditRateOverride",
        )

    def cancel_scheduled_credit_rate_override_change(
        self, id, params: CancelScheduledCreditRateOverrideChangeParams, headers=None
    ) -> CancelScheduledCreditRateOverrideChangeResponse:
        jsonKeys = {}
        options = {
            "isIdempotent": True,
        }
        return request.send(
            "post",
            request.uri_path(
                "metered_features", id, "cancel_scheduled_credit_rate_override_change"
            ),
            self.env,
            cast(Dict[Any, Any], params),
            headers,
            CancelScheduledCreditRateOverrideChangeResponse,
            None,
            False,
            jsonKeys,
            options,
            resource="creditRateOverride",
            operation="cancelScheduledCreditRateOverrideChange",
        )
