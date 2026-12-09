from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_operation import BatchOperation, BatchOperationDict


class BatchRequest(SdkBaseModel):
    operations: list[BatchOperation]


class BatchRequestDict(TypedDict):
    operations: list[BatchOperationDict]
