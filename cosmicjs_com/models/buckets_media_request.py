from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BucketsMediaRequest(SdkBaseModel):
    folder: Optional[str] = UNSET
    alt_text: Optional[str] = UNSET
    """Images only."""

    metadata: Optional[dict[str, Any]] = UNSET
    trigger_webhook: Optional[bool] = UNSET


class BucketsMediaRequestDict(TypedDict):
    folder: NotRequired[str]
    alt_text: NotRequired[str]
    metadata: NotRequired[dict[str, Any]]
    trigger_webhook: NotRequired[bool]
