from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .media_media_response import MediaMediaResponse, MediaMediaResponseDict


class MediaResponse(SdkBaseModel):
    media: MediaMediaResponse


class MediaResponseDict(TypedDict):
    media: MediaMediaResponseDict
