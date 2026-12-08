# FeatureDetails

Account capabilities and customer-configurable feature flags.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**enable_contact_features** | **bool** | True, if you want to use Contact Delivery Tools.  Otherwise, false | [optional] 
**needs_sms_verification** | **bool** |  | [optional] 
**is_google_account** | **bool** |  | [optional] 
**is_ee_logo_required** | **bool** |  | [optional] 
**is_trusted** | **bool** |  | [optional] 
**disable_global_contacts** | **bool** |  | [optional] 
**untrusted_device_alert_disabled** | **bool** |  | [optional] 

## Example

```python
from ElasticEmail.models.feature_details import FeatureDetails

# TODO update the JSON string below
json = "{}"
# create an instance of FeatureDetails from a JSON string
feature_details_instance = FeatureDetails.from_json(json)
# print the JSON string representation of the object
print(FeatureDetails.to_json())

# convert the object into a dict
feature_details_dict = feature_details_instance.to_dict()
# create an instance of FeatureDetails from a dict
feature_details_from_dict = FeatureDetails.from_dict(feature_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


