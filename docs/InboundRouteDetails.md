# InboundRouteDetails

An inbound route: which mail it matches, and what is done with it.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | Identifier of the route, a UUID, used in its path. | 
**name** | **str** | Name the route is listed under, unique on the account. | 
**filter_type** | [**InboundFilterType**](InboundFilterType.md) |  | 
**filter** | **str** | Pattern the recipient address or subject is matched against, ignoring case. See FilterType for the patterns. | 
**action** | [**InboundAction**](InboundAction.md) |  | 
**destination** | **str** | Email address mail is forwarded to (ForwardToEmail) or URL it is posted to (NotifyViaHttp, NotifyViaHttpRaw). Absent for Stop. | [optional] 
**position** | **int** | Where the route runs among the account&#39;s routes, 1 being first. Every route whose filter matches runs, in this order, until a matching Stop route ends the run. | 

## Example

```python
from ElasticEmail.models.inbound_route_details import InboundRouteDetails

# TODO update the JSON string below
json = "{}"
# create an instance of InboundRouteDetails from a JSON string
inbound_route_details_instance = InboundRouteDetails.from_json(json)
# print the JSON string representation of the object
print(InboundRouteDetails.to_json())

# convert the object into a dict
inbound_route_details_dict = inbound_route_details_instance.to_dict()
# create an instance of InboundRouteDetails from a dict
inbound_route_details_from_dict = InboundRouteDetails.from_dict(inbound_route_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


