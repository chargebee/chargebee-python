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

    class CreateCreditRateParams(TypedDict):
        credit_unit_id: Required[str]
        conversion_model: Required["CreditRate.ConversionModel"]
        package_size: NotRequired[float]
        credit_cost: Required[float]
        note: NotRequired[str]

    class UpdateCreditRateParams(TypedDict):
        change_option: Required["CreditRate.ChangeOption"]
        conversion_model: NotRequired["CreditRate.ConversionModel"]
        package_size: NotRequired[float]
        credit_cost: NotRequired[float]
        note: NotRequired[str]

    class SetCreditRateOverrideParams(TypedDict):
        subscription_id: Required[str]
        conversion_model: Required["CreditRate.ConversionModel"]
        package_size: NotRequired[float]
        credit_cost: Required[float]
        note: NotRequired[str]

    class RetrieveCreditRateOverrideParams(TypedDict):
        subscription_id: Required[str]

    class RemoveCreditRateOverrideParams(TypedDict):
        subscription_id: Required[str]
        note: NotRequired[str]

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
            resource="creditRate",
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
            resource="creditRate",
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
            resource="creditRate",
            operation="removeCreditRateOverride",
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
