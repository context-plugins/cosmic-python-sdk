<!-- Generated file — do not edit; regenerated with the SDK. -->

# Objects — operations

Accessor: `client.objects` · Source: `cosmicjs_com/apis/objects.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.objects.batch_objects

- **Route**: `POST /buckets/{slug}/objects/batch`
- **Auth**: `write_key`
- **Signature**: `def batch_objects(slug: str, body: BatchRequest | BatchRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `slug`, `body`
- **Params**: `slug` — path · `body` — JSON body
- **Returns (parsed)**: `BucketsObjectsBatchResponse`
- **Returns (raw)**: `ApiResult[BucketsObjectsBatchResponse, BatchObjectsErrorBody]`
- **Error**: `BatchObjectsErrorBody` — **Case A (typed)**
- **Error arms**: `BucketsObjectsBatch400ErrorBatchObjects` [400] · `BucketsObjectsBatch401ErrorBatchObjects` [401] · `BucketsObjectsBatch402ErrorBatchObjects` [402] · `BucketsObjectsBatch404ErrorBatchObjects` [404] · `BucketsObjectsBatch429ErrorBatchObjects` [429] · `BucketsObjectsBatch500ErrorBatchObjects` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BatchRequest` | `cosmicjs_com/models/batch_request.py` |
| `BatchRequestDict` | `cosmicjs_com/models/batch_request.py` |
| `BucketsObjectsBatchResponse` | `cosmicjs_com/models/buckets_objects_batch_response.py` |
| `BatchObjectsErrorBody` | `cosmicjs_com/errors/batch_objects_error.py` |
| `BucketsObjectsBatch400ErrorBatchObjects` | `cosmicjs_com/models/buckets_objects_batch400_error_batch_objects.py` |
| `BucketsObjectsBatch401ErrorBatchObjects` | `cosmicjs_com/models/buckets_objects_batch401_error_batch_objects.py` |
| `BucketsObjectsBatch402ErrorBatchObjects` | `cosmicjs_com/models/buckets_objects_batch402_error_batch_objects.py` |
| `BucketsObjectsBatch404ErrorBatchObjects` | `cosmicjs_com/models/buckets_objects_batch404_error_batch_objects.py` |
| `BucketsObjectsBatch429ErrorBatchObjects` | `cosmicjs_com/models/buckets_objects_batch429_error_batch_objects.py` |
| `BucketsObjectsBatch500ErrorBatchObjects` | `cosmicjs_com/models/buckets_objects_batch500_error_batch_objects.py` |

### client.objects.create_object

- **Route**: `POST /buckets/{slug}/objects`
- **Auth**: `write_key`
- **Signature**: `def create_object(slug: str, body: ObjectCreate | ObjectCreateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `slug`, `body`
- **Params**: `slug` — path · `body` — JSON body
- **Returns (parsed)**: `ObjectResponse`
- **Returns (raw)**: `ApiResult[ObjectResponse, CreateObjectErrorBody]`
- **Error**: `CreateObjectErrorBody` — **Case A (typed)**
- **Error arms**: `BucketsObjects400ErrorModel` [400] · `BucketsObjects401ErrorModel` [401] · `BucketsObjects402ErrorModel` [402] · `BucketsObjects404ErrorModel` [404] · `BucketsObjects429ErrorModel` [429] · `BucketsObjects500ErrorModel` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ObjectCreate` | `cosmicjs_com/models/object_create.py` |
| `ObjectCreateDict` | `cosmicjs_com/models/object_create.py` |
| `ObjectResponse` | `cosmicjs_com/models/object_response.py` |
| `CreateObjectErrorBody` | `cosmicjs_com/errors/create_object_error.py` |
| `BucketsObjects400ErrorModel` | `cosmicjs_com/models/buckets_objects400_error_model.py` |
| `BucketsObjects401ErrorModel` | `cosmicjs_com/models/buckets_objects401_error_model.py` |
| `BucketsObjects402ErrorModel` | `cosmicjs_com/models/buckets_objects402_error_model.py` |
| `BucketsObjects404ErrorModel` | `cosmicjs_com/models/buckets_objects404_error_model.py` |
| `BucketsObjects429ErrorModel` | `cosmicjs_com/models/buckets_objects429_error_model.py` |
| `BucketsObjects500ErrorModel` | `cosmicjs_com/models/buckets_objects500_error_model.py` |

### client.objects.delete_object

- **Route**: `DELETE /buckets/{slug}/objects/{object_id}`
- **Auth**: `write_key`
- **Signature**: `def delete_object(slug: str, object_id: str, *, trigger_webhook: bool | None = False, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `slug`, `object_id`
- **Params**: `slug` — path · `object_id` — path · `trigger_webhook` — query
- **Returns (parsed)**: `BucketsObjectsResponse`
- **Returns (raw)**: `ApiResult[BucketsObjectsResponse, DeleteObjectErrorBody]`
- **Error**: `DeleteObjectErrorBody` — **Case A (typed)**
- **Error arms**: `BucketsObjects401ErrorModel` [401] · `BucketsObjects402ErrorModel` [402] · `BucketsObjects404ErrorModel` [404] · `BucketsObjects429ErrorModel` [429] · `BucketsObjects500ErrorModel` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BucketsObjectsResponse` | `cosmicjs_com/models/buckets_objects_response.py` |
| `DeleteObjectErrorBody` | `cosmicjs_com/errors/delete_object_error.py` |
| `BucketsObjects401ErrorModel` | `cosmicjs_com/models/buckets_objects401_error_model.py` |
| `BucketsObjects402ErrorModel` | `cosmicjs_com/models/buckets_objects402_error_model.py` |
| `BucketsObjects404ErrorModel` | `cosmicjs_com/models/buckets_objects404_error_model.py` |
| `BucketsObjects429ErrorModel` | `cosmicjs_com/models/buckets_objects429_error_model.py` |
| `BucketsObjects500ErrorModel` | `cosmicjs_com/models/buckets_objects500_error_model.py` |

### client.objects.get_object

- **Route**: `GET /buckets/{slug}/objects/{object_id}`
- **Auth**: `read_key`
- **Signature**: `def get_object(slug: str, object_id: str, *, read_key: str | None = None, preview_token: str | None = None, props: str | None = None, status: Status4VariantPumbdlOrStr | None = None, depth: int | None = 0, use_cache: bool | None = True, pretty: bool | None = False, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `slug`, `object_id`
- **Params**: `slug` — path · `object_id` — path · `read_key` — query · `preview_token` — query · `props` — query · `status` — query · `depth` — query · `use_cache` — query `useCache` · `pretty` — query
- **Returns (parsed)**: `ObjectResponse`
- **Returns (raw)**: `ApiResult[ObjectResponse, GetObjectErrorBody]`
- **Error**: `GetObjectErrorBody` — **Case A (typed)**
- **Error arms**: `BucketsObjects400ErrorModel` [400] · `BucketsObjects401ErrorModel` [401] · `BucketsObjects402ErrorModel` [402] · `BucketsObjects404ErrorModel` [404] · `BucketsObjects429ErrorModel` [429] · `BucketsObjects500ErrorModel` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Status4VariantPumbdlOrStr` | `cosmicjs_com/models/enums/status4_variant_pumbdl.py` |
| `ObjectResponse` | `cosmicjs_com/models/object_response.py` |
| `GetObjectErrorBody` | `cosmicjs_com/errors/get_object_error.py` |
| `BucketsObjects400ErrorModel` | `cosmicjs_com/models/buckets_objects400_error_model.py` |
| `BucketsObjects401ErrorModel` | `cosmicjs_com/models/buckets_objects401_error_model.py` |
| `BucketsObjects402ErrorModel` | `cosmicjs_com/models/buckets_objects402_error_model.py` |
| `BucketsObjects404ErrorModel` | `cosmicjs_com/models/buckets_objects404_error_model.py` |
| `BucketsObjects429ErrorModel` | `cosmicjs_com/models/buckets_objects429_error_model.py` |
| `BucketsObjects500ErrorModel` | `cosmicjs_com/models/buckets_objects500_error_model.py` |

### client.objects.list_objects

- **Route**: `GET /buckets/{slug}/objects`
- **Auth**: `read_key`
- **Signature**: `def list_objects(slug: str, *, read_key: str | None = None, preview_token: str | None = None, query: str | None = None, props: str | None = None, status: Status4VariantPumbdlOrStr | None = None, sort: str | None = "-order", limit: int | None = 1000, skip: int | None = 0, depth: int | None = 0, after: str | None = None, use_cache: bool | None = True, pretty: bool | None = False, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `slug`
- **Params**: `slug` — path · `read_key` — query · `preview_token` — query · `query` — query · `props` — query · `status` — query · `sort` — query · `limit` — query · `skip` — query · `depth` — query · `after` — query · `use_cache` — query `useCache` · `pretty` — query
- **Returns (parsed)**: `ObjectListResponse`
- **Returns (raw)**: `ApiResult[ObjectListResponse, ListObjectsErrorBody]`
- **Error**: `ListObjectsErrorBody` — **Case A (typed)**
- **Error arms**: `BucketsObjects400ErrorModel` [400] · `BucketsObjects401ErrorModel` [401] · `BucketsObjects402ErrorModel` [402] · `BucketsObjects404ErrorModel` [404] · `BucketsObjects413ErrorListObjects` [413] · `BucketsObjects429ErrorModel` [429] · `BucketsObjects500ErrorModel` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Status4VariantPumbdlOrStr` | `cosmicjs_com/models/enums/status4_variant_pumbdl.py` |
| `ObjectListResponse` | `cosmicjs_com/models/object_list_response.py` |
| `ListObjectsErrorBody` | `cosmicjs_com/errors/list_objects_error.py` |
| `BucketsObjects400ErrorModel` | `cosmicjs_com/models/buckets_objects400_error_model.py` |
| `BucketsObjects401ErrorModel` | `cosmicjs_com/models/buckets_objects401_error_model.py` |
| `BucketsObjects402ErrorModel` | `cosmicjs_com/models/buckets_objects402_error_model.py` |
| `BucketsObjects404ErrorModel` | `cosmicjs_com/models/buckets_objects404_error_model.py` |
| `BucketsObjects413ErrorListObjects` | `cosmicjs_com/models/buckets_objects413_error_list_objects.py` |
| `BucketsObjects429ErrorModel` | `cosmicjs_com/models/buckets_objects429_error_model.py` |
| `BucketsObjects500ErrorModel` | `cosmicjs_com/models/buckets_objects500_error_model.py` |

### client.objects.update_object

- **Route**: `PATCH /buckets/{slug}/objects/{object_id}`
- **Auth**: `write_key`
- **Signature**: `def update_object(slug: str, object_id: str, body: BucketsObjectsRequestUpdateObject | BucketsObjectsRequestUpdateObjectDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `slug`, `object_id`, `body`
- **Params**: `slug` — path · `object_id` — path · `body` — JSON body
- **Returns (parsed)**: `ObjectResponse`
- **Returns (raw)**: `ApiResult[ObjectResponse, UpdateObjectErrorBody]`
- **Error**: `UpdateObjectErrorBody` — **Case A (typed)**
- **Error arms**: `BucketsObjects400ErrorModel` [400] · `BucketsObjects401ErrorModel` [401] · `BucketsObjects402ErrorModel` [402] · `BucketsObjects404ErrorModel` [404] · `BucketsObjects429ErrorModel` [429] · `BucketsObjects500ErrorModel` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BucketsObjectsRequestUpdateObject` | `cosmicjs_com/models/buckets_objects_request_update_object.py` |
| `BucketsObjectsRequestUpdateObjectDict` | `cosmicjs_com/models/buckets_objects_request_update_object.py` |
| `ObjectResponse` | `cosmicjs_com/models/object_response.py` |
| `UpdateObjectErrorBody` | `cosmicjs_com/errors/update_object_error.py` |
| `BucketsObjects400ErrorModel` | `cosmicjs_com/models/buckets_objects400_error_model.py` |
| `BucketsObjects401ErrorModel` | `cosmicjs_com/models/buckets_objects401_error_model.py` |
| `BucketsObjects402ErrorModel` | `cosmicjs_com/models/buckets_objects402_error_model.py` |
| `BucketsObjects404ErrorModel` | `cosmicjs_com/models/buckets_objects404_error_model.py` |
| `BucketsObjects429ErrorModel` | `cosmicjs_com/models/buckets_objects429_error_model.py` |
| `BucketsObjects500ErrorModel` | `cosmicjs_com/models/buckets_objects500_error_model.py` |

