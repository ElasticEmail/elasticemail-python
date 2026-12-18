# Api5DnsRecord


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**name** | **str** |  | 
**value** | **str** |  | 

## Example

```python
from ElasticEmail.models.api5_dns_record import Api5DnsRecord

# TODO update the JSON string below
json = "{}"
# create an instance of Api5DnsRecord from a JSON string
api5_dns_record_instance = Api5DnsRecord.from_json(json)
# print the JSON string representation of the object
print(Api5DnsRecord.to_json())

# convert the object into a dict
api5_dns_record_dict = api5_dns_record_instance.to_dict()
# create an instance of Api5DnsRecord from a dict
api5_dns_record_from_dict = Api5DnsRecord.from_dict(api5_dns_record_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


