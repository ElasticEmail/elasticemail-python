# WebhookEvents

The events a webhook is notified of.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**sent** | **bool** | An email was delivered. | 
**opened** | **bool** | A recipient opened an email. | 
**clicked** | **bool** | A recipient clicked a link in an email. | 
**unsubscribed** | **bool** | A recipient unsubscribed. | 
**abuse_report** | **bool** | A recipient reported an email as spam. | 
**error** | **bool** | An email could not be delivered. | 

## Example

```python
from ElasticEmail.models.webhook_events import WebhookEvents

# TODO update the JSON string below
json = "{}"
# create an instance of WebhookEvents from a JSON string
webhook_events_instance = WebhookEvents.from_json(json)
# print the JSON string representation of the object
print(WebhookEvents.to_json())

# convert the object into a dict
webhook_events_dict = webhook_events_instance.to_dict()
# create an instance of WebhookEvents from a dict
webhook_events_from_dict = WebhookEvents.from_dict(webhook_events_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


