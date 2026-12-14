from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAny(str, Enum):
    PUBLISHED = "published"
    DRAFT = "draft"
    ANY = "any"

    __str__ = str.__str__


StatusAnyOrStr: TypeAlias = Annotated[StatusAny | str, open_enum_validator(StatusAny)]
