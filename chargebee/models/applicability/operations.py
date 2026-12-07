from .responses import *
from chargebee import request, environment
from typing import TypedDict, Required, NotRequired, Dict, List, Any, cast
from enum import Enum


@dataclass
class Applicability:
    env: environment.Environment

    class Operator(Enum):
        IS = "is"
        IN = "in"
        CONTAINS = "contains"

        def __str__(self):
            return self.value

    pass
