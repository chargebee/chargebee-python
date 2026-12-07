from .responses import *
from chargebee import request, environment
from typing import TypedDict, Required, NotRequired, Dict, List, Any, cast
from enum import Enum
from chargebee.filters import Filters
from chargebee.models import enums


@dataclass
class Preference:
    env: environment.Environment

    class CriteriaOperator(Enum):
        IS = "is"
        IN = "in"

        def __str__(self):
            return self.value

    class Criteria(TypedDict):
        operand: NotRequired[enums.Operand]
        operator: NotRequired["Preference.CriteriaOperator"]
        values: NotRequired[List[str]]

    class UpsertPreferenceParams(TypedDict):
        id: Required[str]
        value: Required[str]
        allow_override_in_interface: NotRequired[bool]
        level: NotRequired[int]
        criteria: NotRequired[List[Dict[Any, Any]]]

    class ListParams(TypedDict):
        preference_group: Required[Filters.EnumFilter]

    class UpsertParams(TypedDict):
        preferences: NotRequired[List["Preference.UpsertPreferenceParams"]]

    def list(self, params: ListParams, headers=None) -> ListResponse:
        jsonKeys = {}
        options = {}
        return request.send_list_request(
            "get",
            request.uri_path("preferences"),
            self.env,
            cast(Dict[Any, Any], params),
            headers,
            ListResponse,
            None,
            False,
            jsonKeys,
            options,
            resource="preference",
            operation="list",
        )

    def upsert(self, params: UpsertParams, headers=None) -> UpsertResponse:
        jsonKeys = {
            "criteria": 1,
        }
        options = {
            "isIdempotent": True,
        }
        return request.send(
            "post",
            request.uri_path("preferences"),
            self.env,
            cast(Dict[Any, Any], params),
            headers,
            UpsertResponse,
            None,
            False,
            jsonKeys,
            options,
            resource="preference",
            operation="upsert",
        )
