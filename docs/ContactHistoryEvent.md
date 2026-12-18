# ContactHistoryEvent

One event of a contact's history.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**event_type** | [**ContactHistoryEventType**](ContactHistoryEventType.md) |  | 
**event_date** | **datetime** | When it happened. | 
**channel_name** | **str** | The name of the channel or campaign of the email the event concerns, when there is one. | [optional] 
**template_name** | **str** | The name of the template of the email the event concerns, when it is known. | [optional] 
**ip_address** | **str** | The IP address the event came from, when recorded. | [optional] 
**country** | **str** | The country the event came from, when known. | [optional] 
**data** | **str** | More about the event, when recorded. | [optional] 

## Example

```python
from ElasticEmail.models.contact_history_event import ContactHistoryEvent

# TODO update the JSON string below
json = "{}"
# create an instance of ContactHistoryEvent from a JSON string
contact_history_event_instance = ContactHistoryEvent.from_json(json)
# print the JSON string representation of the object
print(ContactHistoryEvent.to_json())

# convert the object into a dict
contact_history_event_dict = contact_history_event_instance.to_dict()
# create an instance of ContactHistoryEvent from a dict
contact_history_event_from_dict = ContactHistoryEvent.from_dict(contact_history_event_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


