from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.openapi_json500_error_get_open_api_spec import OpenapiJson500ErrorGetOpenApiSpec

GetOpenApiSpecErrorBody: TypeAlias = OpenapiJson500ErrorGetOpenApiSpec | RawError


@dataclass(frozen=True, slots=True)
class _GetOpenApiSpecError:
    def map(self, status_code: int, content: bytes) -> GetOpenApiSpecErrorBody:
        match status_code:
            case 500:
                return decode_json[OpenapiJson500ErrorGetOpenApiSpec](content)
            case _:
                return RawError(status_code, content)


get_open_api_spec_error_mapper: Final[ErrorMapper[GetOpenApiSpecErrorBody]] = _GetOpenApiSpecError()
