from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown

PublishAtObject: TypeAlias = Annotated[str | float | None | Unknown, Field(union_mode="left_to_right")]
"""UNIX millisecond timestamp for scheduled publishing."""

PublishAtObjectDict: TypeAlias = str | float | None
