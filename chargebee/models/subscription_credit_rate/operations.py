from .responses import *
from chargebee import request, environment
from typing import TypedDict, Required, NotRequired, Dict, List, Any, cast
from enum import Enum
from chargebee.filters import Filters


@dataclass
class SubscriptionCreditRate:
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

    class ScheduledOverrideConversionModel(Enum):
        UNIT = "unit"
        PACKAGE = "package"

        def __str__(self):
            return self.value

    class ScheduledCreditRate(TypedDict):
        id: Required[str]
        metered_feature_id: Required[str]
        credit_unit_id: Required[str]
        unit: NotRequired[str]
        status: NotRequired["SubscriptionCreditRate.ScheduledCreditRateStatus"]
        conversion_model: NotRequired[
            "SubscriptionCreditRate.ScheduledCreditRateConversionModel"
        ]
        package_size: NotRequired[float]
        credit_cost: NotRequired[float]
        change_option: NotRequired[
            "SubscriptionCreditRate.ScheduledCreditRateChangeOption"
        ]
        effective_from: NotRequired[int]
        effective_to: NotRequired[int]
        version: NotRequired[int]
        updated_at: NotRequired[int]
        note: NotRequired[str]
        created_by: NotRequired[str]
        created_at: NotRequired[int]
        updated_by: NotRequired[str]

    class ScheduledOverride(TypedDict):
        id: Required[str]
        metered_feature_id: Required[str]
        credit_unit_id: Required[str]
        unit: NotRequired[str]
        conversion_model: NotRequired[
            "SubscriptionCreditRate.ScheduledOverrideConversionModel"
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

    class ListSubscriptionCreditRatesForSubscriptionParams(TypedDict):
        limit: NotRequired[int]
        offset: NotRequired[str]
        metered_feature_id: NotRequired[Filters.StringFilter]
        credit_unit_id: NotRequired[Filters.StringFilter]
        status: NotRequired[Filters.EnumFilter]
        is_overridden: NotRequired[Filters.BooleanFilter]
        sort_by: NotRequired[Filters.SortFilter]

    def list_subscription_credit_rates_for_subscription(
        self,
        id,
        params: ListSubscriptionCreditRatesForSubscriptionParams = None,
        headers=None,
    ) -> ListSubscriptionCreditRatesForSubscriptionResponse:
        jsonKeys = {}
        options = {}
        return request.send(
            "get",
            request.uri_path("subscriptions", id, "credit_rates"),
            self.env,
            cast(Dict[Any, Any], params),
            headers,
            ListSubscriptionCreditRatesForSubscriptionResponse,
            None,
            False,
            jsonKeys,
            options,
            resource="subscriptionCreditRate",
            operation="listSubscriptionCreditRatesForSubscription",
        )
