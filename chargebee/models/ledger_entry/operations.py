from .responses import *
from chargebee import request, environment
from typing import TypedDict, Required, NotRequired, Dict, List, Any, cast
from enum import Enum
from chargebee.filters import Filters


@dataclass
class LedgerEntry:
    env: environment.Environment

    class UnitType(Enum):
        CREDIT_UNIT = "credit_unit"

        def __str__(self):
            return self.value

    class AccountType(Enum):
        PROVISIONED = "provisioned"
        OVERDRAFT = "overdraft"

        def __str__(self):
            return self.value

    class ListLedgerEntriesParams(TypedDict):
        limit: NotRequired[int]
        offset: NotRequired[str]
        subscription_id: Required[Filters.StringFilter]
        unit_id: Required[Filters.StringFilter]
        created_at: NotRequired[Filters.TimestampFilter]
        type: NotRequired[Filters.EnumFilter]
        sort_by: NotRequired[Filters.SortFilter]

    def list_ledger_entries(
        self, params: ListLedgerEntriesParams, headers=None
    ) -> ListLedgerEntriesResponse:
        jsonKeys = {}
        options = {}
        return request.send(
            "get",
            request.uri_path("ledger_entries"),
            self.env,
            cast(Dict[Any, Any], params),
            headers,
            ListLedgerEntriesResponse,
            None,
            False,
            jsonKeys,
            options,
            resource="ledgerEntry",
            operation="listLedgerEntries",
        )
