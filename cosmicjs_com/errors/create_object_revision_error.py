from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.buckets_objects_revisions400_error_model import BucketsObjectsRevisions400ErrorModel
from ..models.buckets_objects_revisions401_error_model import BucketsObjectsRevisions401ErrorModel
from ..models.buckets_objects_revisions402_error_model import BucketsObjectsRevisions402ErrorModel
from ..models.buckets_objects_revisions404_error_model import BucketsObjectsRevisions404ErrorModel
from ..models.buckets_objects_revisions429_error_model import BucketsObjectsRevisions429ErrorModel
from ..models.buckets_objects_revisions500_error_model import BucketsObjectsRevisions500ErrorModel

CreateObjectRevisionErrorBody: TypeAlias = (
    BucketsObjectsRevisions400ErrorModel
    | BucketsObjectsRevisions401ErrorModel
    | BucketsObjectsRevisions402ErrorModel
    | BucketsObjectsRevisions404ErrorModel
    | BucketsObjectsRevisions429ErrorModel
    | BucketsObjectsRevisions500ErrorModel
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateObjectRevisionError:
    def map(self, status_code: int, content: bytes) -> CreateObjectRevisionErrorBody:
        match status_code:
            case 400:
                return decode_json[BucketsObjectsRevisions400ErrorModel](content)
            case 401:
                return decode_json[BucketsObjectsRevisions401ErrorModel](content)
            case 402:
                return decode_json[BucketsObjectsRevisions402ErrorModel](content)
            case 404:
                return decode_json[BucketsObjectsRevisions404ErrorModel](content)
            case 429:
                return decode_json[BucketsObjectsRevisions429ErrorModel](content)
            case 500:
                return decode_json[BucketsObjectsRevisions500ErrorModel](content)
            case _:
                return RawError(status_code, content)


create_object_revision_error_mapper: Final[ErrorMapper[CreateObjectRevisionErrorBody]] = _CreateObjectRevisionError()
