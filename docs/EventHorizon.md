# EventHorizon

Retention boundary for a message's event history.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**history_complete** | **bool** | True when delivery reached a final outcome. False while delivery is pending or when the log partition is no longer retained. | 
**detail** | **str** | Why the history is not final yet or why earlier history cannot be returned. | [optional] 

## Example

```python
from ElasticEmail.models.event_horizon import EventHorizon

# TODO update the JSON string below
json = "{}"
# create an instance of EventHorizon from a JSON string
event_horizon_instance = EventHorizon.from_json(json)
# print the JSON string representation of the object
print(EventHorizon.to_json())

# convert the object into a dict
event_horizon_dict = event_horizon_instance.to_dict()
# create an instance of EventHorizon from a dict
event_horizon_from_dict = EventHorizon.from_dict(event_horizon_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


