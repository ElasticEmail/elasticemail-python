# InboundRouteOrder

The order the account's inbound routes run in.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**route_ids** | **List[str]** | Ids of all of the account&#39;s inbound routes, each once, first to run first. | 

## Example

```python
from ElasticEmail.models.inbound_route_order import InboundRouteOrder

# TODO update the JSON string below
json = "{}"
# create an instance of InboundRouteOrder from a JSON string
inbound_route_order_instance = InboundRouteOrder.from_json(json)
# print the JSON string representation of the object
print(InboundRouteOrder.to_json())

# convert the object into a dict
inbound_route_order_dict = inbound_route_order_instance.to_dict()
# create an instance of InboundRouteOrder from a dict
inbound_route_order_from_dict = InboundRouteOrder.from_dict(inbound_route_order_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


