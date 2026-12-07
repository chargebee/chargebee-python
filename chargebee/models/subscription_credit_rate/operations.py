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
