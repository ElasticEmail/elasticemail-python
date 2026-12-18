# WebhookEventChanges

Events to turn on or off. Each event left out, or sent as null, keeps its current setting; false turns it off.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**sent** | **bool** | An email was delivered. | [optional] 
**opened** | **bool** | A recipient opened an email. | [optional] 
**clicked** | **bool** | A recipient clicked a link in an email. | [optional] 
**unsubscribed** | **bool** | A recipient unsubscribed. | [optional] 
**abuse_report** | **bool** | A recipient reported an email as spam. | [optional] 
**error** | **bool** | An email could not be delivered. | [optional] 

## Example

```python
from ElasticEmail.models.webhook_event_changes import WebhookEventChanges

# TODO update the JSON string below
json = "{}"
# create an instance of WebhookEventChanges from a JSON string
webhook_event_changes_instance = WebhookEventChanges.from_json(json)
# print the JSON string representation of the object
print(WebhookEventChanges.to_json())

# convert the object into a dict
webhook_event_changes_dict = webhook_event_changes_instance.to_dict()
# create an instance of WebhookEventChanges from a dict
webhook_event_changes_from_dict = WebhookEventChanges.from_dict(webhook_event_changes_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


