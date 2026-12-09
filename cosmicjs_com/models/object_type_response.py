from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .object_type_object_type_response import ObjectTypeObjectTypeResponse, ObjectTypeObjectTypeResponseDict


class ObjectTypeResponse(SdkBaseModel):
    object_type: ObjectTypeObjectTypeResponse


class ObjectTypeResponseDict(TypedDict):
    object_type: ObjectTypeObjectTypeResponseDict
