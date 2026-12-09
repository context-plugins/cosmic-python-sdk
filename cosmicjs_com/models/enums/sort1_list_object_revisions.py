from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Sort1ListObjectRevisions(str, Enum):
    """Sort order. Prefix with ``-`` for descending."""

    CREATED_AT = "created_at"
    CREATED_AT2 = "-created_at"

    __str__ = str.__str__


Sort1ListObjectRevisionsOrStr: TypeAlias = Annotated[
    Sort1ListObjectRevisions | str, open_enum_validator(Sort1ListObjectRevisions)
]
