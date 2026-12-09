from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BucketsObjectTypesResponse(SdkBaseModel):
    message: str


class BucketsObjectTypesResponseDict(TypedDict):
    message: str
