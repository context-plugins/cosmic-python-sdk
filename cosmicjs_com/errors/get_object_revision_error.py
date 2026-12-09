from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.buckets_objects_revisions_revision_id400_error_get_object_revision import (
    BucketsObjectsRevisionsRevisionId400ErrorGetObjectRevision,
)
from ..models.buckets_objects_revisions_revision_id401_error_get_object_revision import (
    BucketsObjectsRevisionsRevisionId401ErrorGetObjectRevision,
)
from ..models.buckets_objects_revisions_revision_id402_error_get_object_revision import (
    BucketsObjectsRevisionsRevisionId402ErrorGetObjectRevision,
)
from ..models.buckets_objects_revisions_revision_id404_error_get_object_revision import (
    BucketsObjectsRevisionsRevisionId404ErrorGetObjectRevision,
)
from ..models.buckets_objects_revisions_revision_id429_error_get_object_revision import (
    BucketsObjectsRevisionsRevisionId429ErrorGetObjectRevision,
)
from ..models.buckets_objects_revisions_revision_id500_error_get_object_revision import (
    BucketsObjectsRevisionsRevisionId500ErrorGetObjectRevision,
)

GetObjectRevisionErrorBody: TypeAlias = (
    BucketsObjectsRevisionsRevisionId400ErrorGetObjectRevision
    | BucketsObjectsRevisionsRevisionId401ErrorGetObjectRevision
    | BucketsObjectsRevisionsRevisionId402ErrorGetObjectRevision
    | BucketsObjectsRevisionsRevisionId404ErrorGetObjectRevision
    | BucketsObjectsRevisionsRevisionId429ErrorGetObjectRevision
    | BucketsObjectsRevisionsRevisionId500ErrorGetObjectRevision
    | RawError
)


@dataclass(frozen=True, slots=True)
class _GetObjectRevisionError:
    def map(self, status_code: int, content: bytes) -> GetObjectRevisionErrorBody:
        match status_code:
            case 400:
                return decode_json[BucketsObjectsRevisionsRevisionId400ErrorGetObjectRevision](content)
            case 401:
                return decode_json[BucketsObjectsRevisionsRevisionId401ErrorGetObjectRevision](content)
            case 402:
                return decode_json[BucketsObjectsRevisionsRevisionId402ErrorGetObjectRevision](content)
            case 404:
                return decode_json[BucketsObjectsRevisionsRevisionId404ErrorGetObjectRevision](content)
            case 429:
                return decode_json[BucketsObjectsRevisionsRevisionId429ErrorGetObjectRevision](content)
            case 500:
                return decode_json[BucketsObjectsRevisionsRevisionId500ErrorGetObjectRevision](content)
            case _:
                return RawError(status_code, content)


get_object_revision_error_mapper: Final[ErrorMapper[GetObjectRevisionErrorBody]] = _GetObjectRevisionError()
