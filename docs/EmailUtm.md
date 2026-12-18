# EmailUtm

UTM values added to every link in the email.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**source** | **str** | utm_source value. | [optional] 
**medium** | **str** | utm_medium value. | [optional] 
**campaign** | **str** | utm_campaign value. | [optional] 
**content** | **str** | utm_content value. | [optional] 

## Example

```python
from ElasticEmail.models.email_utm import EmailUtm

# TODO update the JSON string below
json = "{}"
# create an instance of EmailUtm from a JSON string
email_utm_instance = EmailUtm.from_json(json)
# print the JSON string representation of the object
print(EmailUtm.to_json())

# convert the object into a dict
email_utm_dict = email_utm_instance.to_dict()
# create an instance of EmailUtm from a dict
email_utm_from_dict = EmailUtm.from_dict(email_utm_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


