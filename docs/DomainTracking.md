# DomainTracking

Click and open tracking set-up.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | [**DomainTrackingType**](DomainTrackingType.md) |  | 
**requested_type** | [**DomainTrackingType**](DomainTrackingType.md) |  | [optional] 
**is_domain_valid** | **bool** | Whether the tracking (rewrite) domain resolves correctly. | 
**status** | [**DomainTrackingStatus**](DomainTrackingStatus.md) |  | 
**certificate** | [**DomainCertificate**](DomainCertificate.md) |  | 

## Example

```python
from ElasticEmail.models.domain_tracking import DomainTracking

# TODO update the JSON string below
json = "{}"
# create an instance of DomainTracking from a JSON string
domain_tracking_instance = DomainTracking.from_json(json)
# print the JSON string representation of the object
print(DomainTracking.to_json())

# convert the object into a dict
domain_tracking_dict = domain_tracking_instance.to_dict()
# create an instance of DomainTracking from a dict
domain_tracking_from_dict = DomainTracking.from_dict(domain_tracking_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


