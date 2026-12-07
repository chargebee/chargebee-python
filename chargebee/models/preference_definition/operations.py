from .responses import *
from chargebee import request, environment
from typing import TypedDict, Required, NotRequired, Dict, List, Any, cast
from enum import Enum
from chargebee.filters import Filters
from chargebee.models import applicability, value_schema, criteria_schema


@dataclass
class PreferenceDefinition:
    env: environment.Environment

    class ApplicabilityOperator(Enum):
        AND = "and"
        OR = "or"

        def __str__(self):
            return self.value

    class ApplicabilityOperator(Enum):
        IS = "is"
        IN = "in"
        CONTAINS = "contains"

        def __str__(self):
            return self.value

    class ListDefinitionsParams(TypedDict):
        preference_group: Required[Filters.EnumFilter]

    def list_definitions(
        self, params: ListDefinitionsParams, headers=None
    ) -> ListDefinitionsResponse:
        jsonKeys = {}
        options = {}
        return request.send(
            "get",
            request.uri_path("preferences", "definitions"),
            self.env,
            cast(Dict[Any, Any], params),
            headers,
            ListDefinitionsResponse,
            None,
            False,
            jsonKeys,
            options,
            resource="preferenceDefinition",
            operation="listDefinitions",
        )
