# ContactConsent

The consent recorded for a contact.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**consent_date** | **datetime** | When the contact gave consent. | [optional] 
**consent_ip** | **str** | The IP address the contact gave consent from. | [optional] 
**consent_tracking** | [**ConsentTracking**](ConsentTracking.md) |  | [optional] 

## Example

```python
from ElasticEmail.models.contact_consent import ContactConsent

# TODO update the JSON string below
json = "{}"
# create an instance of ContactConsent from a JSON string
contact_consent_instance = ContactConsent.from_json(json)
# print the JSON string representation of the object
print(ContactConsent.to_json())

# convert the object into a dict
contact_consent_dict = contact_consent_instance.to_dict()
# create an instance of ContactConsent from a dict
contact_consent_from_dict = ContactConsent.from_dict(contact_consent_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


