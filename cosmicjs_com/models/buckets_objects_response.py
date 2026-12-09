from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BucketsObjectsResponse(SdkBaseModel):
    message: str


class BucketsObjectsResponseDict(TypedDict):
    message: str
