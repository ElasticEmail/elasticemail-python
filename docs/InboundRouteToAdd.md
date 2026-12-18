# InboundRouteToAdd

An inbound route to add. It runs after the account's existing routes; change the order to run it earlier.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | Name to list the route under, at most 255 characters, unique on the account. | 
**filter_type** | [**InboundFilterType**](InboundFilterType.md) |  | 
**filter** | **str** | Pattern to match, at most 255 characters. An EmailAddress filter is an address at one of the account&#39;s domains, such as support@example.com, or one starting with *, such as *@example.com for every address at the domain. The domain is saved in lower case. | 
**action** | [**InboundAction**](InboundAction.md) |  | 
**destination** | **str** | For ForwardToEmail, the email address to forward to, which the route itself must not match. For NotifyViaHttp and NotifyViaHttpRaw, the absolute http or https URL to post to, which must lead to a public internet address. At most 255 characters. Leave it out for Stop. | [optional] 

## Example

```python
from ElasticEmail.models.inbound_route_to_add import InboundRouteToAdd

# TODO update the JSON string below
json = "{}"
# create an instance of InboundRouteToAdd from a JSON string
inbound_route_to_add_instance = InboundRouteToAdd.from_json(json)
# print the JSON string representation of the object
print(InboundRouteToAdd.to_json())

# convert the object into a dict
inbound_route_to_add_dict = inbound_route_to_add_instance.to_dict()
# create an instance of InboundRouteToAdd from a dict
inbound_route_to_add_from_dict = InboundRouteToAdd.from_dict(inbound_route_to_add_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


