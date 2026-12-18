# DomainBounces

Bounce handling set-up.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**uses_verp** | **bool** | Whether bounces are tracked with VERP addresses. | 
**custom_domain** | **str** | Custom domain bounces are returned to, if set. | [optional] 
**is_custom_domain_default** | **bool** | Whether the custom bounce domain is the account default. | 

## Example

```python
from ElasticEmail.models.domain_bounces import DomainBounces

# TODO update the JSON string below
json = "{}"
# create an instance of DomainBounces from a JSON string
domain_bounces_instance = DomainBounces.from_json(json)
# print the JSON string representation of the object
print(DomainBounces.to_json())

# convert the object into a dict
domain_bounces_dict = domain_bounces_instance.to_dict()
# create an instance of DomainBounces from a dict
domain_bounces_from_dict = DomainBounces.from_dict(domain_bounces_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


