<!-- Generated file — do not edit; regenerated with the SDK. -->

# Blocks — operations

Accessor: `client.blocks` · Source: `cosmicjs_com/apis/blocks.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.blocks.list_blocks

- **Route**: `GET /buckets/{slug}/blocks`
- **Auth**: `read_key`
- **Signature**: `def list_blocks(slug: str, *, read_key: str | None = None, pretty: bool | None = False, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `slug`
- **Params**: `slug` — path · `read_key` — query · `pretty` — query
- **Returns (parsed)**: `BlocksResponse`
- **Returns (raw)**: `ApiResult[BlocksResponse, ListBlocksErrorBody]`
- **Error**: `ListBlocksErrorBody` — **Case A (typed)**
- **Error arms**: `BucketsBlocks401ErrorListBlocks` [401] · `BucketsBlocks402ErrorListBlocks` [402] · `BucketsBlocks404ErrorListBlocks` [404] · `BucketsBlocks429ErrorListBlocks` [429] · `BucketsBlocks500ErrorListBlocks` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BlocksResponse` | `cosmicjs_com/models/blocks_response.py` |
| `ListBlocksErrorBody` | `cosmicjs_com/errors/list_blocks_error.py` |
| `BucketsBlocks401ErrorListBlocks` | `cosmicjs_com/models/buckets_blocks401_error_list_blocks.py` |
| `BucketsBlocks402ErrorListBlocks` | `cosmicjs_com/models/buckets_blocks402_error_list_blocks.py` |
| `BucketsBlocks404ErrorListBlocks` | `cosmicjs_com/models/buckets_blocks404_error_list_blocks.py` |
| `BucketsBlocks429ErrorListBlocks` | `cosmicjs_com/models/buckets_blocks429_error_list_blocks.py` |
| `BucketsBlocks500ErrorListBlocks` | `cosmicjs_com/models/buckets_blocks500_error_list_blocks.py` |

