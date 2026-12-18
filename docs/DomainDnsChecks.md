# DomainDnsChecks

Result of the latest DNS record checks.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**spf** | **bool** | Whether a valid SPF record including Elastic Email was found. | 
**dkim** | **bool** | Whether a valid DKIM record was found. | 
**mx** | **bool** | Whether the domain has a valid MX record. | 
**dmarc** | **bool** | Whether a valid DMARC record was found. | 

## Example

```python
from ElasticEmail.models.domain_dns_checks import DomainDnsChecks

# TODO update the JSON string below
json = "{}"
# create an instance of DomainDnsChecks from a JSON string
domain_dns_checks_instance = DomainDnsChecks.from_json(json)
# print the JSON string representation of the object
print(DomainDnsChecks.to_json())

# convert the object into a dict
domain_dns_checks_dict = domain_dns_checks_instance.to_dict()
# create an instance of DomainDnsChecks from a dict
domain_dns_checks_from_dict = DomainDnsChecks.from_dict(domain_dns_checks_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


