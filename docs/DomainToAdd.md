# DomainToAdd

A domain to add to the account.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The domain name to send from, e.g. example.com. Without a protocol, port or path. | 
**set_as_default** | **bool** | Whether to make this domain the account&#39;s default sender. Applied once its SPF record verifies, not before. | [optional] 

## Example

```python
from ElasticEmail.models.domain_to_add import DomainToAdd

# TODO update the JSON string below
json = "{}"
# create an instance of DomainToAdd from a JSON string
domain_to_add_instance = DomainToAdd.from_json(json)
# print the JSON string representation of the object
print(DomainToAdd.to_json())

# convert the object into a dict
domain_to_add_dict = domain_to_add_instance.to_dict()
# create an instance of DomainToAdd from a dict
domain_to_add_from_dict = DomainToAdd.from_dict(domain_to_add_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


