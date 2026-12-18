# ContactCustomField

A contact's value for one of the account's custom contact fields.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The field&#39;s name. | 
**value** | **str** | The contact&#39;s value for the field, as text. | [optional] 

## Example

```python
from ElasticEmail.models.contact_custom_field import ContactCustomField

# TODO update the JSON string below
json = "{}"
# create an instance of ContactCustomField from a JSON string
contact_custom_field_instance = ContactCustomField.from_json(json)
# print the JSON string representation of the object
print(ContactCustomField.to_json())

# convert the object into a dict
contact_custom_field_dict = contact_custom_field_instance.to_dict()
# create an instance of ContactCustomField from a dict
contact_custom_field_from_dict = ContactCustomField.from_dict(contact_custom_field_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


