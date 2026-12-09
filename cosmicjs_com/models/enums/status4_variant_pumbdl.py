from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status4VariantPumbdl(str, Enum):
    """Which version of each Object to return. ``any`` returns the latest draft or published version."""

    PUBLISHED = "published"
    DRAFT = "draft"
    ANY = "any"

    __str__ = str.__str__


Status4VariantPumbdlOrStr: TypeAlias = Annotated[Status4VariantPumbdl | str, open_enum_validator(Status4VariantPumbdl)]
