# EmailHeader

A custom email header.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The header&#39;s name, e.g. X-Campaign. | 
**value** | **str** | The header&#39;s value. | 

## Example

```python
from ElasticEmail.models.email_header import EmailHeader

# TODO update the JSON string below
json = "{}"
# create an instance of EmailHeader from a JSON string
email_header_instance = EmailHeader.from_json(json)
# print the JSON string representation of the object
print(EmailHeader.to_json())

# convert the object into a dict
email_header_dict = email_header_instance.to_dict()
# create an instance of EmailHeader from a dict
email_header_from_dict = EmailHeader.from_dict(email_header_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


