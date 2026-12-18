# WebhookDelivery

How a webhook's notifications are sent. Get: an HTTP GET with the event's fields in the query string. PostJson: an HTTP POST with the event's fields as a JSON object body. Prefer PostJson for a signed webhook, because proxies and frameworks that re-encode a URL can break the signature of a GET.

## Enum

* `GET` (value: `'Get'`)

* `POSTJSON` (value: `'PostJson'`)

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


