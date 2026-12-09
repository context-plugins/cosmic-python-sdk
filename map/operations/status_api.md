<!-- Generated file — do not edit; regenerated with the SDK. -->

# StatusApi — operations

Accessor: `client.status_api` · Source: `cosmicjs_com/apis/status_api.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.status_api.get_open_api_spec

- **Route**: `GET /openapi.json`
- **Signature**: `def get_open_api_spec(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `OpenapiJsonResponseGetOpenApiSpec`
- **Returns (raw)**: `ApiResult[OpenapiJsonResponseGetOpenApiSpec, GetOpenApiSpecErrorBody]`
- **Error**: `GetOpenApiSpecErrorBody` — **Case A (typed)**
- **Error arms**: `OpenapiJson500ErrorGetOpenApiSpec` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpenapiJsonResponseGetOpenApiSpec` | `cosmicjs_com/models/openapi_json_response_get_open_api_spec.py` |
| `GetOpenApiSpecErrorBody` | `cosmicjs_com/errors/get_open_api_spec_error.py` |
| `OpenapiJson500ErrorGetOpenApiSpec` | `cosmicjs_com/models/openapi_json500_error_get_open_api_spec.py` |

### client.status_api.get_status

- **Route**: `GET /status`
- **Signature**: `def get_status(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `StatusResponse`
- **Returns (raw)**: `ApiResult[StatusResponse, GetStatusErrorBody]`
- **Error**: `GetStatusErrorBody` — **Case A (typed)**
- **Error arms**: `Status500ErrorGetStatus` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusResponse` | `cosmicjs_com/models/status_response.py` |
| `GetStatusErrorBody` | `cosmicjs_com/errors/get_status_error.py` |
| `Status500ErrorGetStatus` | `cosmicjs_com/models/status500_error_get_status.py` |

