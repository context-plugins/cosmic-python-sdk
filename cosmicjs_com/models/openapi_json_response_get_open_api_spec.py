from __future__ import annotations

from typing import Any

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OpenapiJsonResponseGetOpenApiSpec(SdkBaseModel):
    openapi: str
    info: dict[str, Any]
    paths: dict[str, Any]


class OpenapiJsonResponseGetOpenApiSpecDict(TypedDict):
    openapi: str
    info: dict[str, Any]
    paths: dict[str, Any]
