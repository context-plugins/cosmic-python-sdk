from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BucketsMediaResponse(SdkBaseModel):
    message: str


class BucketsMediaResponseDict(TypedDict):
    message: str
