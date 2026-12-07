from dataclasses import dataclass
from chargebee.model import Model
from typing import Dict, List, Any
from chargebee.response import Response
from chargebee.models import invoice


@dataclass
class InvoiceRetryContextResponse(Model):
    raw_data: Dict[Any, Any] = None
    invoice_id: str = None
    retry_segment_id: str = None
    retry_segment_name: str = None
    retry_settings: Dict[Any, Any] = None


@dataclass
class ListInvoiceRetryContextResponse:
    invoice: "invoice.InvoiceResponse"
    invoice_retry_context: InvoiceRetryContextResponse


@dataclass
class ListResponse(Response):
    list: List[ListInvoiceRetryContextResponse]
    next_offset: str = None
