from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.buckets_media400_error_model import BucketsMedia400ErrorModel
from ..models.buckets_media401_error_model import BucketsMedia401ErrorModel
from ..models.buckets_media402_error_model import BucketsMedia402ErrorModel
from ..models.buckets_media404_error_model import BucketsMedia404ErrorModel
from ..models.buckets_media429_error_model import BucketsMedia429ErrorModel
from ..models.buckets_media500_error_model import BucketsMedia500ErrorModel

UpdateMediaErrorBody: TypeAlias = (
    BucketsMedia400ErrorModel
    | BucketsMedia401ErrorModel
    | BucketsMedia402ErrorModel
    | BucketsMedia404ErrorModel
    | BucketsMedia429ErrorModel
    | BucketsMedia500ErrorModel
    | RawError
)


@dataclass(frozen=True, slots=True)
class _UpdateMediaError:
    def map(self, status_code: int, content: bytes) -> UpdateMediaErrorBody:
        match status_code:
            case 400:
                return decode_json[BucketsMedia400ErrorModel](content)
            case 401:
                return decode_json[BucketsMedia401ErrorModel](content)
            case 402:
                return decode_json[BucketsMedia402ErrorModel](content)
            case 404:
                return decode_json[BucketsMedia404ErrorModel](content)
            case 429:
                return decode_json[BucketsMedia429ErrorModel](content)
            case 500:
                return decode_json[BucketsMedia500ErrorModel](content)
            case _:
                return RawError(status_code, content)


update_media_error_mapper: Final[ErrorMapper[UpdateMediaErrorBody]] = _UpdateMediaError()
