from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .operation import Operation, OperationDict


class BucketsObjectsBatchResponse(SdkBaseModel):
    operations: list[Operation]


class BucketsObjectsBatchResponseDict(TypedDict):
    operations: list[OperationDict]
