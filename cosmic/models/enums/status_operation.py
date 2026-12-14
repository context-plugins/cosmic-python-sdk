from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusOperation(str, Enum):
    SUCCESS = "success"
    ERROR = "error"

    __str__ = str.__str__


StatusOperationOrStr: TypeAlias = Annotated[StatusOperation | str, open_enum_validator(StatusOperation)]
