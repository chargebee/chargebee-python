from .responses import *
from chargebee import request, environment
from typing import TypedDict, Required, NotRequired, Dict, List, Any, cast
from chargebee.models import allowed_value, item


@dataclass
class CriteriaValueSchema:
    env: environment.Environment

    pass
