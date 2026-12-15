from .responses import *
from chargebee import request, environment
from typing import TypedDict, Required, NotRequired, Dict, List, Any, cast
from enum import Enum


@dataclass
class CreditRate:
    env: environment.Environment

    class Status(Enum):
        ACTIVE = "active"
        ARCHIVED = "archived"

        def __str__(self):
            return self.value

    class ConversionModel(Enum):
        UNIT = "unit"
        PACKAGE = "package"

        def __str__(self):
            return self.value

    class ChangeOption(Enum):
        GRANDFATHERED = "grandfathered"
        END_OF_TERM = "end_of_term"
        IMMEDIATELY = "immediately"

        def __str__(self):
            return self.value

    class VersionStatus(Enum):
        SCHEDULED = "scheduled"
        CURRENT = "current"
        SUPERSEDED = "superseded"

        def __str__(self):
            return self.value

    class ScheduledCreditRateStatus(Enum):
        ACTIVE = "active"
        ARCHIVED = "archived"

        def __str__(self):
            return self.value

    class ScheduledCreditRateConversionModel(Enum):
        UNIT = "unit"
        PACKAGE = "package"

        def __str__(self):
            return self.value

    class ScheduledCreditRateChangeOption(Enum):
        GRANDFATHERED = "grandfathered"
        END_OF_TERM = "end_of_term"
        IMMEDIATELY = "immediately"

        def __str__(self):
            return self.value

    class ScheduledCreditRate(TypedDict):
        id: Required[str]
        metered_feature_id: Required[str]
        credit_unit_id: Required[str]
        unit: NotRequired[str]
        status: NotRequired["CreditRate.ScheduledCreditRateStatus"]
        conversion_model: NotRequired["CreditRate.ScheduledCreditRateConversionModel"]
        package_size: NotRequired[float]
        credit_cost: NotRequired[float]
        change_option: NotRequired["CreditRate.ScheduledCreditRateChangeOption"]
        effective_from: NotRequired[int]
        effective_to: NotRequired[int]
        version: NotRequired[int]
        updated_at: NotRequired[int]
        note: NotRequired[str]
        created_by: NotRequired[str]
        created_at: NotRequired[int]
        updated_by: NotRequired[str]

    class CreateCreditRateParams(TypedDict):
        credit_unit_id: Required[str]
        conversion_model: Required["CreditRate.ConversionModel"]
        package_size: NotRequired[float]
        credit_cost: Required[float]
        note: NotRequired[str]

    class UpdateCreditRateParams(TypedDict):
        change_option: Required["CreditRate.ChangeOption"]
        effective_from: NotRequired[int]
        conversion_model: NotRequired["CreditRate.ConversionModel"]
        package_size: NotRequired[float]
        credit_cost: NotRequired[float]
        note: NotRequired[str]

    class CancelScheduledCreditRateChangeParams(TypedDict):
        version: Required[int]

    class ListCreditRateVersionsForMeteredFeatureParams(TypedDict):
        limit: NotRequired[int]
        offset: NotRequired[str]

    def create_credit_rate(
        self, id, params: CreateCreditRateParams, headers=None
    ) -> CreateCreditRateResponse:
        jsonKeys = {}
        options = {
            "isIdempotent": True,
        }
        return request.send(
            "post",
            request.uri_path("metered_features", id, "create_credit_rate"),
            self.env,
            cast(Dict[Any, Any], params),
            headers,
            CreateCreditRateResponse,
            None,
            False,
            jsonKeys,
            options,
            resource="creditRate",
            operation="createCreditRate",
        )

    def update_credit_rate(
        self, id, params: UpdateCreditRateParams, headers=None
    ) -> UpdateCreditRateResponse:
        jsonKeys = {}
        options = {
            "isIdempotent": True,
        }
        return request.send(
            "post",
            request.uri_path("metered_features", id, "update_credit_rate"),
            self.env,
            cast(Dict[Any, Any], params),
            headers,
            UpdateCreditRateResponse,
            None,
            False,
            jsonKeys,
            options,
            resource="creditRate",
            operation="updateCreditRate",
        )

    def retrieve_credit_rate(self, id, headers=None) -> RetrieveCreditRateResponse:
        jsonKeys = {}
        options = {}
        return request.send(
            "get",
            request.uri_path("metered_features", id, "credit_rate"),
            self.env,
            None,
            headers,
            RetrieveCreditRateResponse,
            None,
            False,
            jsonKeys,
            options,
            resource="creditRate",
            operation="retrieveCreditRate",
        )

    def cancel_scheduled_credit_rate_change(
        self, id, params: CancelScheduledCreditRateChangeParams, headers=None
    ) -> CancelScheduledCreditRateChangeResponse:
        jsonKeys = {}
        options = {
            "isIdempotent": True,
        }
        return request.send(
            "post",
            request.uri_path(
                "metered_features", id, "cancel_scheduled_credit_rate_change"
            ),
            self.env,
            cast(Dict[Any, Any], params),
            headers,
            CancelScheduledCreditRateChangeResponse,
            None,
            False,
            jsonKeys,
            options,
            resource="creditRate",
            operation="cancelScheduledCreditRateChange",
        )

    def list_credit_rate_versions_for_metered_feature(
        self,
        id,
        params: ListCreditRateVersionsForMeteredFeatureParams = None,
        headers=None,
    ) -> ListCreditRateVersionsForMeteredFeatureResponse:
        jsonKeys = {}
        options = {}
        return request.send(
            "get",
            request.uri_path("metered_features", id, "credit_rate_versions"),
            self.env,
            cast(Dict[Any, Any], params),
            headers,
            ListCreditRateVersionsForMeteredFeatureResponse,
            None,
            False,
            jsonKeys,
            options,
            resource="creditRate",
            operation="listCreditRateVersionsForMeteredFeature",
        )
