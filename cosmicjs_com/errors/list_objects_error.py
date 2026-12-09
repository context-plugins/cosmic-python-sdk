from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.buckets_objects400_error_model import BucketsObjects400ErrorModel
from ..models.buckets_objects401_error_model import BucketsObjects401ErrorModel
from ..models.buckets_objects402_error_model import BucketsObjects402ErrorModel
from ..models.buckets_objects404_error_model import BucketsObjects404ErrorModel
from ..models.buckets_objects413_error_list_objects import BucketsObjects413ErrorListObjects
from ..models.buckets_objects429_error_model import BucketsObjects429ErrorModel
from ..models.buckets_objects500_error_model import BucketsObjects500ErrorModel

ListObjectsErrorBody: TypeAlias = (
    BucketsObjects400ErrorModel
    | BucketsObjects401ErrorModel
    | BucketsObjects402ErrorModel
    | BucketsObjects404ErrorModel
    | BucketsObjects413ErrorListObjects
    | BucketsObjects429ErrorModel
    | BucketsObjects500ErrorModel
    | RawError
)


@dataclass(frozen=True, slots=True)
class _ListObjectsError:
    def map(self, status_code: int, content: bytes) -> ListObjectsErrorBody:
        match status_code:
            case 400:
                return decode_json[BucketsObjects400ErrorModel](content)
            case 401:
                return decode_json[BucketsObjects401ErrorModel](content)
            case 402:
                return decode_json[BucketsObjects402ErrorModel](content)
            case 404:
                return decode_json[BucketsObjects404ErrorModel](content)
            case 413:
                return decode_json[BucketsObjects413ErrorListObjects](content)
            case 429:
                return decode_json[BucketsObjects429ErrorModel](content)
            case 500:
                return decode_json[BucketsObjects500ErrorModel](content)
            case _:
                return RawError(status_code, content)


list_objects_error_mapper: Final[ErrorMapper[ListObjectsErrorBody]] = _ListObjectsError()
