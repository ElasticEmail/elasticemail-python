# MessageEvent

One recorded delivery or engagement event.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | [**EventType**](EventType.md) |  | 
**var_date** | **datetime** | UTC time at which the event was recorded. | 
**next_try_on** | **datetime** | UTC time at which a temporarily failed delivery will be retried. | [optional] 
**message** | **str** | Error or bounce detail when the event includes one. | [optional] 
**to** | **str** | Recipient address associated with the event. | [optional] 
**message_category** | [**EventMessageCategory**](EventMessageCategory.md) |  | [optional] 
**ip_address** | **str** | Sending IP address, when the event records one. | [optional] 
**pool_name** | **str** | Name of the sending pool, when the event records one. | [optional] 

## Example

```python
from ElasticEmail.models.message_event import MessageEvent

# TODO update the JSON string below
json = "{}"
# create an instance of MessageEvent from a JSON string
message_event_instance = MessageEvent.from_json(json)
# print the JSON string representation of the object
print(MessageEvent.to_json())

# convert the object into a dict
message_event_dict = message_event_instance.to_dict()
# create an instance of MessageEvent from a dict
message_event_from_dict = MessageEvent.from_dict(message_event_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


