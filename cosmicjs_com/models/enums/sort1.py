from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Sort1(str, Enum):
    CREATED_AT = "created_at"
    CREATED_AT2 = "-created_at"

    __str__ = str.__str__


Sort1OrStr: TypeAlias = Annotated[Sort1 | str, open_enum_validator(Sort1)]
