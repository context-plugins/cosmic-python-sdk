from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .object_variant_usqyhx import ObjectVariantUsqyhx, ObjectVariantUsqyhxDict


class ObjectResponse(SdkBaseModel):
    object_: ObjectVariantUsqyhx = Field(alias="object")


class ObjectResponseDict(TypedDict):
    object_: ObjectVariantUsqyhxDict
