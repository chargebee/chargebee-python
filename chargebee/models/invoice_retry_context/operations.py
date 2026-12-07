from .responses import *
from chargebee import request, environment
from typing import TypedDict, Required, NotRequired, Dict, List, Any, cast
from chargebee.filters import Filters


@dataclass
class InvoiceRetryContext:
    env: environment.Environment

    class ListInvoiceParams(TypedDict):
        dunning_status: NotRequired[Filters.EnumFilter]

    class ListParams(TypedDict):
        limit: NotRequired[int]
        offset: NotRequired[str]
        invoice: NotRequired["InvoiceRetryContext.ListInvoiceParams"]
        invoice_id: NotRequired[Filters.StringFilter]
        retry_segment_id: NotRequired[Filters.StringFilter]

    def list(self, params: ListParams = None, headers=None) -> ListResponse:
        jsonKeys = {}
        options = {}
        return request.send_list_request(
            "get",
            request.uri_path("invoice_retry_contexts"),
            self.env,
            cast(Dict[Any, Any], params),
            headers,
            ListResponse,
            None,
            False,
            jsonKeys,
            options,
            resource="invoiceRetryContext",
            operation="list",
        )
