from .responses import *
from chargebee import request, environment
from typing import TypedDict, Required, NotRequired, Dict, List, Any, cast
from enum import Enum


@dataclass
class CreditRateOverride:
    env: environment.Environment

    class ConversionModel(Enum):
        UNIT = "unit"
        PACKAGE = "package"

        def __str__(self):
            return self.value

    pass
