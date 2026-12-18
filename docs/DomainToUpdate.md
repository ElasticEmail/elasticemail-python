# DomainToUpdate

Changes to a domain's bounce handling and tracking certificate.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**uses_verp** | **bool** | Whether bounces for this domain are returned to a VERP address rather than the sender. | [optional] 
**custom_bounces_domain** | **str** | Domain that bounces are addressed to, e.g. bounces.example.com. Null leaves it unset. | [optional] 
**is_custom_bounces_domain_default** | **bool** | Whether the custom bounces domain is used by default. | [optional] 
**certificate_status** | [**DomainCertificateStatus**](DomainCertificateStatus.md) |  | [optional] 

## Example

```python
from ElasticEmail.models.domain_to_update import DomainToUpdate

# TODO update the JSON string below
json = "{}"
# create an instance of DomainToUpdate from a JSON string
domain_to_update_instance = DomainToUpdate.from_json(json)
# print the JSON string representation of the object
print(DomainToUpdate.to_json())

# convert the object into a dict
domain_to_update_dict = domain_to_update_instance.to_dict()
# create an instance of DomainToUpdate from a dict
domain_to_update_from_dict = DomainToUpdate.from_dict(domain_to_update_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


