# WebhookEventsToAdd

The events to notify a new webhook of. Each event left out, or sent as null, is off.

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
from ElasticEmail.models.webhook_events_to_add import WebhookEventsToAdd

# TODO update the JSON string below
json = "{}"
# create an instance of WebhookEventsToAdd from a JSON string
webhook_events_to_add_instance = WebhookEventsToAdd.from_json(json)
# print the JSON string representation of the object
print(WebhookEventsToAdd.to_json())

# convert the object into a dict
webhook_events_to_add_dict = webhook_events_to_add_instance.to_dict()
# create an instance of WebhookEventsToAdd from a dict
webhook_events_to_add_from_dict = WebhookEventsToAdd.from_dict(webhook_events_to_add_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


