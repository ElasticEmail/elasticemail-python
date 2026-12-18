# WebhookDetails

A webhook: the endpoint Elastic Email notifies, and the events it is notified of.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | Identifier of the webhook, a UUID, used in its path and sent with every signed notification as X-ElasticEmail-Webhook-Id. | 
**name** | **str** | Name the webhook is listed under, when it was given one. | [optional] 
**url** | **str** | Endpoint the notifications are sent to. | 
**is_enabled** | **bool** | Whether notifications are sent. A disabled webhook keeps its settings and sends nothing. | 
**events** | [**WebhookEvents**](WebhookEvents.md) |  | 
**notify_once_per_email** | **bool** | Whether only the first occurrence of each event is sent for an email, rather than every occurrence. | 
**signing_enabled** | **bool** | Whether every request carries an HMAC-SHA256 signature made with the webhook&#39;s signing secret. Chosen when the webhook is added and cannot be changed. | 
**delivery_method** | [**WebhookDelivery**](WebhookDelivery.md) |  | 
**signing_secret** | **str** | Secret the signatures are made with. Present only in the response that adds a signed webhook and in the one that rotates its secret, and never returned again: store it when it is returned. | [optional] 
**created_at** | **datetime** | When the webhook was added, when known. | [optional] 
**updated_at** | **datetime** | When the webhook was last changed, when it has been. | [optional] 

## Example

```python
from ElasticEmail.models.webhook_details import WebhookDetails

# TODO update the JSON string below
json = "{}"
# create an instance of WebhookDetails from a JSON string
webhook_details_instance = WebhookDetails.from_json(json)
# print the JSON string representation of the object
print(WebhookDetails.to_json())

# convert the object into a dict
webhook_details_dict = webhook_details_instance.to_dict()
# create an instance of WebhookDetails from a dict
webhook_details_from_dict = WebhookDetails.from_dict(webhook_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


