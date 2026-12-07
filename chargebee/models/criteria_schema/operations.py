from .responses import *
from chargebee import request, environment
from typing import TypedDict, Required, NotRequired, Dict, List, Any, cast
from chargebee.models import value_schema


@dataclass
class CriteriaSchema:
    env: environment.Environment

    pass
