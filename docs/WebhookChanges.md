# WebhookChanges

Changes to a webhook. Every field is optional: a field left out, or sent as null, keeps its current value, while false is a value like any other and turns the setting off. Signing and the delivery method cannot be changed.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | New name, at most 150 characters. Left out or null keeps the current one; a blank name is refused. | [optional] 
**url** | **str** | New absolute http or https URL, at most 200 characters, that leads to a public internet address, not a private, loopback or other internal one. A URL other than the current one must answer a test notification, sent and signed the way the webhook sends, with a 2xx status before it is saved; the current URL sent back unchanged is not tested again. Left out or null keeps the current one; an empty URL is refused. | [optional] 
**is_enabled** | **bool** | True to send notifications, false to stop sending them. Left out or null keeps the current state. | [optional] 
**events** | [**WebhookEventChanges**](WebhookEventChanges.md) |  | [optional] 
**notify_once_per_email** | **bool** | True to send only the first occurrence of each event for an email, false to send every occurrence. Left out or null keeps the current setting. | [optional] 

## Example

```python
from ElasticEmail.models.webhook_changes import WebhookChanges

# TODO update the JSON string below
json = "{}"
# create an instance of WebhookChanges from a JSON string
webhook_changes_instance = WebhookChanges.from_json(json)
# print the JSON string representation of the object
print(WebhookChanges.to_json())

# convert the object into a dict
webhook_changes_dict = webhook_changes_instance.to_dict()
# create an instance of WebhookChanges from a dict
webhook_changes_from_dict = WebhookChanges.from_dict(webhook_changes_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


