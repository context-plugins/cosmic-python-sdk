from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.buckets_objects_batch400_error_batch_objects import BucketsObjectsBatch400ErrorBatchObjects
from ..models.buckets_objects_batch401_error_batch_objects import BucketsObjectsBatch401ErrorBatchObjects
from ..models.buckets_objects_batch402_error_batch_objects import BucketsObjectsBatch402ErrorBatchObjects
from ..models.buckets_objects_batch404_error_batch_objects import BucketsObjectsBatch404ErrorBatchObjects
from ..models.buckets_objects_batch429_error_batch_objects import BucketsObjectsBatch429ErrorBatchObjects
from ..models.buckets_objects_batch500_error_batch_objects import BucketsObjectsBatch500ErrorBatchObjects

BatchObjectsErrorBody: TypeAlias = (
    BucketsObjectsBatch400ErrorBatchObjects
    | BucketsObjectsBatch401ErrorBatchObjects
    | BucketsObjectsBatch402ErrorBatchObjects
    | BucketsObjectsBatch404ErrorBatchObjects
    | BucketsObjectsBatch429ErrorBatchObjects
    | BucketsObjectsBatch500ErrorBatchObjects
    | RawError
)


@dataclass(frozen=True, slots=True)
class _BatchObjectsError:
    def map(self, status_code: int, content: bytes) -> BatchObjectsErrorBody:
        match status_code:
            case 400:
                return decode_json[BucketsObjectsBatch400ErrorBatchObjects](content)
            case 401:
                return decode_json[BucketsObjectsBatch401ErrorBatchObjects](content)
            case 402:
                return decode_json[BucketsObjectsBatch402ErrorBatchObjects](content)
            case 404:
                return decode_json[BucketsObjectsBatch404ErrorBatchObjects](content)
            case 429:
                return decode_json[BucketsObjectsBatch429ErrorBatchObjects](content)
            case 500:
                return decode_json[BucketsObjectsBatch500ErrorBatchObjects](content)
            case _:
                return RawError(status_code, content)


batch_objects_error_mapper: Final[ErrorMapper[BatchObjectsErrorBody]] = _BatchObjectsError()
