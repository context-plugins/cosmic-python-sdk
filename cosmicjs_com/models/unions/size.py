from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown

Size: TypeAlias = Annotated[str | int | Unknown, Field(union_mode="left_to_right")]
"""File size in bytes."""

SizeDict: TypeAlias = str | int
