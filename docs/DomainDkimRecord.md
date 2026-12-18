# DomainDkimRecord

DKIM record to publish for the domain.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**selector** | **str** | DKIM selector. | 
**host_name** | **str** | Fully qualified host name to create the TXT record under, e.g. api._domainkey.example.com. | 
**record_value** | **str** | Value of the TXT record. | 

## Example

```python
from ElasticEmail.models.domain_dkim_record import DomainDkimRecord

# TODO update the JSON string below
json = "{}"
# create an instance of DomainDkimRecord from a JSON string
domain_dkim_record_instance = DomainDkimRecord.from_json(json)
# print the JSON string representation of the object
print(DomainDkimRecord.to_json())

# convert the object into a dict
domain_dkim_record_dict = domain_dkim_record_instance.to_dict()
# create an instance of DomainDkimRecord from a dict
domain_dkim_record_from_dict = DomainDkimRecord.from_dict(domain_dkim_record_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


