from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown

UnpublishAtObject: TypeAlias = Annotated[str | float | None | Unknown, Field(union_mode="left_to_right")]
"""UNIX millisecond timestamp for scheduled unpublishing."""

UnpublishAtObjectDict: TypeAlias = str | float | None
