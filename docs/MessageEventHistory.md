# MessageEventHistory

All events recorded for one message, together with whether the account's retained log partition contains its complete history.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message_id** | **str** | The message identifier that was read. | 
**transaction_id** | **str** | The transaction that sent this message, when retained event records identify it. | [optional] 
**events** | [**List[MessageEvent]**](MessageEvent.md) | Every retained public event for this recipient, in chronological order. | 
**event_horizon** | [**EventHorizon**](EventHorizon.md) |  | 

## Example

```python
from ElasticEmail.models.message_event_history import MessageEventHistory

# TODO update the JSON string below
json = "{}"
# create an instance of MessageEventHistory from a JSON string
message_event_history_instance = MessageEventHistory.from_json(json)
# print the JSON string representation of the object
print(MessageEventHistory.to_json())

# convert the object into a dict
message_event_history_dict = message_event_history_instance.to_dict()
# create an instance of MessageEventHistory from a dict
message_event_history_from_dict = MessageEventHistory.from_dict(message_event_history_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


