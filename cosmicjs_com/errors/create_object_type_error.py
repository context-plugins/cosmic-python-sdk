from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.buckets_object_types400_error_model import BucketsObjectTypes400ErrorModel
from ..models.buckets_object_types401_error_model import BucketsObjectTypes401ErrorModel
from ..models.buckets_object_types402_error_model import BucketsObjectTypes402ErrorModel
from ..models.buckets_object_types404_error_model import BucketsObjectTypes404ErrorModel
from ..models.buckets_object_types429_error_model import BucketsObjectTypes429ErrorModel
from ..models.buckets_object_types500_error_model import BucketsObjectTypes500ErrorModel

CreateObjectTypeErrorBody: TypeAlias = (
    BucketsObjectTypes400ErrorModel
    | BucketsObjectTypes401ErrorModel
    | BucketsObjectTypes402ErrorModel
    | BucketsObjectTypes404ErrorModel
    | BucketsObjectTypes429ErrorModel
    | BucketsObjectTypes500ErrorModel
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateObjectTypeError:
    def map(self, status_code: int, content: bytes) -> CreateObjectTypeErrorBody:
        match status_code:
            case 400:
                return decode_json[BucketsObjectTypes400ErrorModel](content)
            case 401:
                return decode_json[BucketsObjectTypes401ErrorModel](content)
            case 402:
                return decode_json[BucketsObjectTypes402ErrorModel](content)
            case 404:
                return decode_json[BucketsObjectTypes404ErrorModel](content)
            case 429:
                return decode_json[BucketsObjectTypes429ErrorModel](content)
            case 500:
                return decode_json[BucketsObjectTypes500ErrorModel](content)
            case _:
                return RawError(status_code, content)


create_object_type_error_mapper: Final[ErrorMapper[CreateObjectTypeErrorBody]] = _CreateObjectTypeError()
