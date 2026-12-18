# DomainDetails

A sending domain configured for the account, with the state of the DNS records Elastic Email checks.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The domain name, e.g. example.com. | 
**is_default** | **bool** | Whether the account&#39;s default sender uses this domain. | 
**requires_verification** | **bool** | True while SPF, DKIM or the tracking domain still fail verification; emails from the domain may be delivered poorly until fixed. | 
**has_ever_been_verified** | **bool** | Whether the domain passed verification at least once. | 
**dns** | [**DomainDnsChecks**](DomainDnsChecks.md) |  | 
**dkim_record** | [**DomainDkimRecord**](DomainDkimRecord.md) |  | [optional] 
**tracking** | [**DomainTracking**](DomainTracking.md) |  | 
**bounces** | [**DomainBounces**](DomainBounces.md) |  | 
**is_marked_for_deletion** | **bool** | Whether the domain&#39;s HTTPS tracking is scheduled for removal. | 

## Example

```python
from ElasticEmail.models.domain_details import DomainDetails

# TODO update the JSON string below
json = "{}"
# create an instance of DomainDetails from a JSON string
domain_details_instance = DomainDetails.from_json(json)
# print the JSON string representation of the object
print(DomainDetails.to_json())

# convert the object into a dict
domain_details_dict = domain_details_instance.to_dict()
# create an instance of DomainDetails from a dict
domain_details_from_dict = DomainDetails.from_dict(domain_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


