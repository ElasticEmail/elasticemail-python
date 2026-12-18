# DomainRestriction

Whether a domain may be used as a sending domain at all.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The domain that was checked. | 
**is_restricted** | **bool** | Whether the domain is a free provider or otherwise not allowed as a sending domain. | 

## Example

```python
from ElasticEmail.models.domain_restriction import DomainRestriction

# TODO update the JSON string below
json = "{}"
# create an instance of DomainRestriction from a JSON string
domain_restriction_instance = DomainRestriction.from_json(json)
# print the JSON string representation of the object
print(DomainRestriction.to_json())

# convert the object into a dict
domain_restriction_dict = domain_restriction_instance.to_dict()
# create an instance of DomainRestriction from a dict
domain_restriction_from_dict = DomainRestriction.from_dict(domain_restriction_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


