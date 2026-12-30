# Survey Sparrow API reference

All Survey Sparrow calls go through Deskline unified dispatch:

```
POST /v1/platform/dispatch
{ "serviceId": "survey-sparrow", "category": "forms",
  "resource": "<resource>", "operation": "<operation>",
  "consumerId": "<end user id>", "record": { }, "id": "<record id>",
  "limit": 25, "cursor": "<cursor>", "scopes": ["<resource>:read"] }
```

List responses carry `data` plus a `pagination` block with
`nextCursor` and `hasMore`. Errors use the shared Deskline
envelope: `code`, `message`, `fix`, `guideUrl`, and `details`
with a `requestId`.

## Resources

### records

Operations: list, get, create, update, void, delete and batch.
Custom fields: lossless.

| Operation | Client method |
| --- | --- |
| list | `list_records(limit=, cursor=), list_all_records(), iterate_records()` |
| get | `get_records(record_id)` |
| create | `create_records(record)` |
| update | `update_records(record_id, record)` |
| void | `void_records(record_id)` |
| delete | `delete_records(record_id)` |
| batch | `batch_records(records, item_operation=)` |

## Platform endpoints this client also uses

| Endpoint | Purpose |
| --- | --- |
| POST /v1/platform/dispatch | Every resource operation above |
| GET /v1/platform/coverage | Live coverage list for all connectors |
| GET /v1/end-users, POST /v1/end-users | End users for hosted connect |
| POST /v1/auth-sessions | Hosted connect sessions |
| GET /v1/webhook-endpoints, POST /v1/webhook-endpoints | Webhook endpoints |
| GET /health | Service health |
