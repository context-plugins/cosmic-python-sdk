from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown

UnpublishAtObjectUpdate: TypeAlias = Annotated[str | float | None | Unknown, Field(union_mode="left_to_right")]
"""UNIX millisecond timestamp. Send ``null`` to clear."""

UnpublishAtObjectUpdateDict: TypeAlias = str | float | None
