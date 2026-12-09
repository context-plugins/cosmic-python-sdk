<!-- Generated file — do not edit; regenerated with the SDK. -->

# ObjectTypes — operations

Accessor: `client.object_types` · Source: `cosmicjs_com/apis/object_types.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.object_types.create_object_type

- **Route**: `POST /buckets/{slug}/object-types`
- **Auth**: `write_key`
- **Signature**: `def create_object_type(slug: str, body: ObjectTypeCreate | ObjectTypeCreateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `slug`, `body`
- **Params**: `slug` — path · `body` — JSON body
- **Returns (parsed)**: `ObjectTypeResponse`
- **Returns (raw)**: `ApiResult[ObjectTypeResponse, CreateObjectTypeErrorBody]`
- **Error**: `CreateObjectTypeErrorBody` — **Case A (typed)**
- **Error arms**: `BucketsObjectTypes400ErrorModel` [400] · `BucketsObjectTypes401ErrorModel` [401] · `BucketsObjectTypes402ErrorModel` [402] · `BucketsObjectTypes404ErrorModel` [404] · `BucketsObjectTypes429ErrorModel` [429] · `BucketsObjectTypes500ErrorModel` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ObjectTypeCreate` | `cosmicjs_com/models/object_type_create.py` |
| `ObjectTypeCreateDict` | `cosmicjs_com/models/object_type_create.py` |
| `ObjectTypeResponse` | `cosmicjs_com/models/object_type_response.py` |
| `CreateObjectTypeErrorBody` | `cosmicjs_com/errors/create_object_type_error.py` |
| `BucketsObjectTypes400ErrorModel` | `cosmicjs_com/models/buckets_object_types400_error_model.py` |
| `BucketsObjectTypes401ErrorModel` | `cosmicjs_com/models/buckets_object_types401_error_model.py` |
| `BucketsObjectTypes402ErrorModel` | `cosmicjs_com/models/buckets_object_types402_error_model.py` |
| `BucketsObjectTypes404ErrorModel` | `cosmicjs_com/models/buckets_object_types404_error_model.py` |
| `BucketsObjectTypes429ErrorModel` | `cosmicjs_com/models/buckets_object_types429_error_model.py` |
| `BucketsObjectTypes500ErrorModel` | `cosmicjs_com/models/buckets_object_types500_error_model.py` |

### client.object_types.delete_object_type

- **Route**: `DELETE /buckets/{slug}/object-types/{type_slug}`
- **Auth**: `write_key`
- **Signature**: `def delete_object_type(slug: str, type_slug: str, *, trigger_webhook: bool | None = False, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `slug`, `type_slug`
- **Params**: `slug` — path · `type_slug` — path · `trigger_webhook` — query
- **Returns (parsed)**: `BucketsObjectTypesResponse`
- **Returns (raw)**: `ApiResult[BucketsObjectTypesResponse, DeleteObjectTypeErrorBody]`
- **Error**: `DeleteObjectTypeErrorBody` — **Case A (typed)**
- **Error arms**: `BucketsObjectTypes401ErrorModel` [401] · `BucketsObjectTypes402ErrorModel` [402] · `BucketsObjectTypes404ErrorModel` [404] · `BucketsObjectTypes429ErrorModel` [429] · `BucketsObjectTypes500ErrorModel` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BucketsObjectTypesResponse` | `cosmicjs_com/models/buckets_object_types_response.py` |
| `DeleteObjectTypeErrorBody` | `cosmicjs_com/errors/delete_object_type_error.py` |
| `BucketsObjectTypes401ErrorModel` | `cosmicjs_com/models/buckets_object_types401_error_model.py` |
| `BucketsObjectTypes402ErrorModel` | `cosmicjs_com/models/buckets_object_types402_error_model.py` |
| `BucketsObjectTypes404ErrorModel` | `cosmicjs_com/models/buckets_object_types404_error_model.py` |
| `BucketsObjectTypes429ErrorModel` | `cosmicjs_com/models/buckets_object_types429_error_model.py` |
| `BucketsObjectTypes500ErrorModel` | `cosmicjs_com/models/buckets_object_types500_error_model.py` |

### client.object_types.get_object_type

- **Route**: `GET /buckets/{slug}/object-types/{type_slug}`
- **Auth**: `read_key`
- **Signature**: `def get_object_type(slug: str, type_slug: str, *, read_key: str | None = None, pretty: bool | None = False, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `slug`, `type_slug`
- **Params**: `slug` — path · `type_slug` — path · `read_key` — query · `pretty` — query
- **Returns (parsed)**: `ObjectTypeResponse`
- **Returns (raw)**: `ApiResult[ObjectTypeResponse, GetObjectTypeErrorBody]`
- **Error**: `GetObjectTypeErrorBody` — **Case A (typed)**
- **Error arms**: `BucketsObjectTypes401ErrorModel` [401] · `BucketsObjectTypes402ErrorModel` [402] · `BucketsObjectTypes404ErrorModel` [404] · `BucketsObjectTypes429ErrorModel` [429] · `BucketsObjectTypes500ErrorModel` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ObjectTypeResponse` | `cosmicjs_com/models/object_type_response.py` |
| `GetObjectTypeErrorBody` | `cosmicjs_com/errors/get_object_type_error.py` |
| `BucketsObjectTypes401ErrorModel` | `cosmicjs_com/models/buckets_object_types401_error_model.py` |
| `BucketsObjectTypes402ErrorModel` | `cosmicjs_com/models/buckets_object_types402_error_model.py` |
| `BucketsObjectTypes404ErrorModel` | `cosmicjs_com/models/buckets_object_types404_error_model.py` |
| `BucketsObjectTypes429ErrorModel` | `cosmicjs_com/models/buckets_object_types429_error_model.py` |
| `BucketsObjectTypes500ErrorModel` | `cosmicjs_com/models/buckets_object_types500_error_model.py` |

### client.object_types.list_object_types

- **Route**: `GET /buckets/{slug}/object-types`
- **Auth**: `read_key`
- **Signature**: `def list_object_types(slug: str, *, read_key: str | None = None, pretty: bool | None = False, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `slug`
- **Params**: `slug` — path · `read_key` — query · `pretty` — query
- **Returns (parsed)**: `ObjectTypeListResponse`
- **Returns (raw)**: `ApiResult[ObjectTypeListResponse, ListObjectTypesErrorBody]`
- **Error**: `ListObjectTypesErrorBody` — **Case A (typed)**
- **Error arms**: `BucketsObjectTypes401ErrorModel` [401] · `BucketsObjectTypes402ErrorModel` [402] · `BucketsObjectTypes404ErrorModel` [404] · `BucketsObjectTypes429ErrorModel` [429] · `BucketsObjectTypes500ErrorModel` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ObjectTypeListResponse` | `cosmicjs_com/models/object_type_list_response.py` |
| `ListObjectTypesErrorBody` | `cosmicjs_com/errors/list_object_types_error.py` |
| `BucketsObjectTypes401ErrorModel` | `cosmicjs_com/models/buckets_object_types401_error_model.py` |
| `BucketsObjectTypes402ErrorModel` | `cosmicjs_com/models/buckets_object_types402_error_model.py` |
| `BucketsObjectTypes404ErrorModel` | `cosmicjs_com/models/buckets_object_types404_error_model.py` |
| `BucketsObjectTypes429ErrorModel` | `cosmicjs_com/models/buckets_object_types429_error_model.py` |
| `BucketsObjectTypes500ErrorModel` | `cosmicjs_com/models/buckets_object_types500_error_model.py` |

### client.object_types.update_object_type

- **Route**: `PATCH /buckets/{slug}/object-types/{type_slug}`
- **Auth**: `write_key`
- **Signature**: `def update_object_type(slug: str, type_slug: str, body: BucketsObjectTypesRequestUpdateObjectType | BucketsObjectTypesRequestUpdateObjectTypeDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `slug`, `type_slug`, `body`
- **Params**: `slug` — path · `type_slug` — path · `body` — JSON body
- **Returns (parsed)**: `ObjectTypeResponse`
- **Returns (raw)**: `ApiResult[ObjectTypeResponse, UpdateObjectTypeErrorBody]`
- **Error**: `UpdateObjectTypeErrorBody` — **Case A (typed)**
- **Error arms**: `BucketsObjectTypes400ErrorModel` [400] · `BucketsObjectTypes401ErrorModel` [401] · `BucketsObjectTypes402ErrorModel` [402] · `BucketsObjectTypes404ErrorModel` [404] · `BucketsObjectTypes429ErrorModel` [429] · `BucketsObjectTypes500ErrorModel` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BucketsObjectTypesRequestUpdateObjectType` | `cosmicjs_com/models/buckets_object_types_request_update_object_type.py` |
| `BucketsObjectTypesRequestUpdateObjectTypeDict` | `cosmicjs_com/models/buckets_object_types_request_update_object_type.py` |
| `ObjectTypeResponse` | `cosmicjs_com/models/object_type_response.py` |
| `UpdateObjectTypeErrorBody` | `cosmicjs_com/errors/update_object_type_error.py` |
| `BucketsObjectTypes400ErrorModel` | `cosmicjs_com/models/buckets_object_types400_error_model.py` |
| `BucketsObjectTypes401ErrorModel` | `cosmicjs_com/models/buckets_object_types401_error_model.py` |
| `BucketsObjectTypes402ErrorModel` | `cosmicjs_com/models/buckets_object_types402_error_model.py` |
| `BucketsObjectTypes404ErrorModel` | `cosmicjs_com/models/buckets_object_types404_error_model.py` |
| `BucketsObjectTypes429ErrorModel` | `cosmicjs_com/models/buckets_object_types429_error_model.py` |
| `BucketsObjectTypes500ErrorModel` | `cosmicjs_com/models/buckets_object_types500_error_model.py` |

