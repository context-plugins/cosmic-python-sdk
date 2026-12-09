from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.buckets_blocks401_error_list_blocks import BucketsBlocks401ErrorListBlocks
from ..models.buckets_blocks402_error_list_blocks import BucketsBlocks402ErrorListBlocks
from ..models.buckets_blocks404_error_list_blocks import BucketsBlocks404ErrorListBlocks
from ..models.buckets_blocks429_error_list_blocks import BucketsBlocks429ErrorListBlocks
from ..models.buckets_blocks500_error_list_blocks import BucketsBlocks500ErrorListBlocks

ListBlocksErrorBody: TypeAlias = (
    BucketsBlocks401ErrorListBlocks
    | BucketsBlocks402ErrorListBlocks
    | BucketsBlocks404ErrorListBlocks
    | BucketsBlocks429ErrorListBlocks
    | BucketsBlocks500ErrorListBlocks
    | RawError
)


@dataclass(frozen=True, slots=True)
class _ListBlocksError:
    def map(self, status_code: int, content: bytes) -> ListBlocksErrorBody:
        match status_code:
            case 401:
                return decode_json[BucketsBlocks401ErrorListBlocks](content)
            case 402:
                return decode_json[BucketsBlocks402ErrorListBlocks](content)
            case 404:
                return decode_json[BucketsBlocks404ErrorListBlocks](content)
            case 429:
                return decode_json[BucketsBlocks429ErrorListBlocks](content)
            case 500:
                return decode_json[BucketsBlocks500ErrorListBlocks](content)
            case _:
                return RawError(status_code, content)


list_blocks_error_mapper: Final[ErrorMapper[ListBlocksErrorBody]] = _ListBlocksError()
