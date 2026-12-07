from dataclasses import dataclass
from chargebee.model import Model
from typing import Dict, List, Any
from chargebee.response import Response


@dataclass
class RetrySegmentResponse(Model):
    raw_data: Dict[Any, Any] = None
    id: str = None
    name: str = None
    retry_type: str = None
    enabled: bool = None
    priority: int = None
    criteria: Dict[Any, Any] = None
    retry_settings: Dict[Any, Any] = None


@dataclass
class RetrieveResponse(Response):
    retry_segment: RetrySegmentResponse


@dataclass
class ListRetrySegmentResponse:
    retry_segment: RetrySegmentResponse


@dataclass
class ListResponse(Response):
    list: List[ListRetrySegmentResponse]
    next_offset: str = None
