# InboundRouteChanges

Changes to an inbound route. Every field is optional: a field left out, or sent as null, keeps its current value. The route is checked as a whole after the change, as if it were added.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | New name, at most 255 characters. Left out or null keeps the current one; a blank name is refused. | [optional] 
**filter_type** | [**InboundFilterType**](InboundFilterType.md) |  | [optional] 
**filter** | **str** | New pattern, as InboundRouteToAdd describes. Left out or null keeps the current one. | [optional] 
**action** | [**InboundAction**](InboundAction.md) |  | [optional] 
**destination** | **str** | New destination, as InboundRouteToAdd describes. Left out or null keeps the current one where it suits the action: an email address for ForwardToEmail, a URL for NotifyViaHttp and NotifyViaHttpRaw. | [optional] 

## Example

```python
from ElasticEmail.models.inbound_route_changes import InboundRouteChanges

# TODO update the JSON string below
json = "{}"
# create an instance of InboundRouteChanges from a JSON string
inbound_route_changes_instance = InboundRouteChanges.from_json(json)
# print the JSON string representation of the object
print(InboundRouteChanges.to_json())

# convert the object into a dict
inbound_route_changes_dict = inbound_route_changes_instance.to_dict()
# create an instance of InboundRouteChanges from a dict
inbound_route_changes_from_dict = InboundRouteChanges.from_dict(inbound_route_changes_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


