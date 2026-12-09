<!-- Generated file — do not edit; regenerated with the SDK. -->

# ObjectRevisions — operations

Accessor: `client.object_revisions` · Source: `cosmicjs_com/apis/object_revisions.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.object_revisions.create_object_revision

- **Route**: `POST /buckets/{slug}/objects/{object_id}/revisions`
- **Auth**: `write_key`
- **Signature**: `def create_object_revision(slug: str, object_id: str, body: BucketsObjectsRevisionsRequest | BucketsObjectsRevisionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `slug`, `object_id`, `body`
- **Params**: `slug` — path · `object_id` — path · `body` — JSON body
- **Returns (parsed)**: `RevisionResponse`
- **Returns (raw)**: `ApiResult[RevisionResponse, CreateObjectRevisionErrorBody]`
- **Error**: `CreateObjectRevisionErrorBody` — **Case A (typed)**
- **Error arms**: `BucketsObjectsRevisions400ErrorModel` [400] · `BucketsObjectsRevisions401ErrorModel` [401] · `BucketsObjectsRevisions402ErrorModel` [402] · `BucketsObjectsRevisions404ErrorModel` [404] · `BucketsObjectsRevisions429ErrorModel` [429] · `BucketsObjectsRevisions500ErrorModel` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BucketsObjectsRevisionsRequest` | `cosmicjs_com/models/buckets_objects_revisions_request.py` |
| `BucketsObjectsRevisionsRequestDict` | `cosmicjs_com/models/buckets_objects_revisions_request.py` |
| `RevisionResponse` | `cosmicjs_com/models/revision_response.py` |
| `CreateObjectRevisionErrorBody` | `cosmicjs_com/errors/create_object_revision_error.py` |
| `BucketsObjectsRevisions400ErrorModel` | `cosmicjs_com/models/buckets_objects_revisions400_error_model.py` |
| `BucketsObjectsRevisions401ErrorModel` | `cosmicjs_com/models/buckets_objects_revisions401_error_model.py` |
| `BucketsObjectsRevisions402ErrorModel` | `cosmicjs_com/models/buckets_objects_revisions402_error_model.py` |
| `BucketsObjectsRevisions404ErrorModel` | `cosmicjs_com/models/buckets_objects_revisions404_error_model.py` |
| `BucketsObjectsRevisions429ErrorModel` | `cosmicjs_com/models/buckets_objects_revisions429_error_model.py` |
| `BucketsObjectsRevisions500ErrorModel` | `cosmicjs_com/models/buckets_objects_revisions500_error_model.py` |

### client.object_revisions.get_object_revision

- **Route**: `GET /buckets/{slug}/objects/{object_id}/revisions/{revision_id}`
- **Auth**: `read_key`
- **Signature**: `def get_object_revision(slug: str, object_id: str, revision_id: str, *, read_key: str | None = None, preview_token: str | None = None, props: str | None = None, use_cache: bool | None = True, pretty: bool | None = False, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `slug`, `object_id`, `revision_id`
- **Params**: `slug` — path · `object_id` — path · `revision_id` — path · `read_key` — query · `preview_token` — query · `props` — query · `use_cache` — query `useCache` · `pretty` — query
- **Returns (parsed)**: `RevisionResponse`
- **Returns (raw)**: `ApiResult[RevisionResponse, GetObjectRevisionErrorBody]`
- **Error**: `GetObjectRevisionErrorBody` — **Case A (typed)**
- **Error arms**: `BucketsObjectsRevisionsRevisionId400ErrorGetObjectRevision` [400] · `BucketsObjectsRevisionsRevisionId401ErrorGetObjectRevision` [401] · `BucketsObjectsRevisionsRevisionId402ErrorGetObjectRevision` [402] · `BucketsObjectsRevisionsRevisionId404ErrorGetObjectRevision` [404] · `BucketsObjectsRevisionsRevisionId429ErrorGetObjectRevision` [429] · `BucketsObjectsRevisionsRevisionId500ErrorGetObjectRevision` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RevisionResponse` | `cosmicjs_com/models/revision_response.py` |
| `GetObjectRevisionErrorBody` | `cosmicjs_com/errors/get_object_revision_error.py` |
| `BucketsObjectsRevisionsRevisionId400ErrorGetObjectRevision` | `cosmicjs_com/models/buckets_objects_revisions_revision_id400_error_get_object_revision.py` |
| `BucketsObjectsRevisionsRevisionId401ErrorGetObjectRevision` | `cosmicjs_com/models/buckets_objects_revisions_revision_id401_error_get_object_revision.py` |
| `BucketsObjectsRevisionsRevisionId402ErrorGetObjectRevision` | `cosmicjs_com/models/buckets_objects_revisions_revision_id402_error_get_object_revision.py` |
| `BucketsObjectsRevisionsRevisionId404ErrorGetObjectRevision` | `cosmicjs_com/models/buckets_objects_revisions_revision_id404_error_get_object_revision.py` |
| `BucketsObjectsRevisionsRevisionId429ErrorGetObjectRevision` | `cosmicjs_com/models/buckets_objects_revisions_revision_id429_error_get_object_revision.py` |
| `BucketsObjectsRevisionsRevisionId500ErrorGetObjectRevision` | `cosmicjs_com/models/buckets_objects_revisions_revision_id500_error_get_object_revision.py` |

### client.object_revisions.list_object_revisions

- **Route**: `GET /buckets/{slug}/objects/{object_id}/revisions`
- **Auth**: `read_key`
- **Signature**: `def list_object_revisions(slug: str, object_id: str, *, read_key: str | None = None, preview_token: str | None = None, props: str | None = None, sort: Sort1ListObjectRevisionsOrStr | None = None, limit: int | None = 1000, skip: int | None = 0, use_cache: bool | None = True, pretty: bool | None = False, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `slug`, `object_id`
- **Params**: `slug` — path · `object_id` — path · `read_key` — query · `preview_token` — query · `props` — query · `sort` — query · `limit` — query · `skip` — query · `use_cache` — query `useCache` · `pretty` — query
- **Returns (parsed)**: `RevisionListResponse`
- **Returns (raw)**: `ApiResult[RevisionListResponse, ListObjectRevisionsErrorBody]`
- **Error**: `ListObjectRevisionsErrorBody` — **Case A (typed)**
- **Error arms**: `BucketsObjectsRevisions400ErrorModel` [400] · `BucketsObjectsRevisions401ErrorModel` [401] · `BucketsObjectsRevisions402ErrorModel` [402] · `BucketsObjectsRevisions404ErrorModel` [404] · `BucketsObjectsRevisions429ErrorModel` [429] · `BucketsObjectsRevisions500ErrorModel` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Sort1ListObjectRevisionsOrStr` | `cosmicjs_com/models/enums/sort1_list_object_revisions.py` |
| `RevisionListResponse` | `cosmicjs_com/models/revision_list_response.py` |
| `ListObjectRevisionsErrorBody` | `cosmicjs_com/errors/list_object_revisions_error.py` |
| `BucketsObjectsRevisions400ErrorModel` | `cosmicjs_com/models/buckets_objects_revisions400_error_model.py` |
| `BucketsObjectsRevisions401ErrorModel` | `cosmicjs_com/models/buckets_objects_revisions401_error_model.py` |
| `BucketsObjectsRevisions402ErrorModel` | `cosmicjs_com/models/buckets_objects_revisions402_error_model.py` |
| `BucketsObjectsRevisions404ErrorModel` | `cosmicjs_com/models/buckets_objects_revisions404_error_model.py` |
| `BucketsObjectsRevisions429ErrorModel` | `cosmicjs_com/models/buckets_objects_revisions429_error_model.py` |
| `BucketsObjectsRevisions500ErrorModel` | `cosmicjs_com/models/buckets_objects_revisions500_error_model.py` |

