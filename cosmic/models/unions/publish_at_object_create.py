from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown

PublishAtObjectCreate: TypeAlias = Annotated[str | float | Unknown, Field(union_mode="left_to_right")]
"""UNIX millisecond timestamp."""

PublishAtObjectCreateDict: TypeAlias = str | float
