from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown

PublishAt: TypeAlias = Annotated[str | float | Unknown, Field(union_mode="left_to_right")]
"""UNIX millisecond timestamp."""

PublishAtDict: TypeAlias = str | float
