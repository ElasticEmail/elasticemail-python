# ContactToAdd

A contact to add, or to update when the account already has a contact with this address.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** | The contact&#39;s email address. | 
**status** | [**ContactStatus**](ContactStatus.md) |  | [optional] 
**first_name** | **str** | The contact&#39;s first name. | [optional] 
**last_name** | **str** | The contact&#39;s last name. | [optional] 
**custom_fields** | [**List[ContactCustomField]**](ContactCustomField.md) | Values for the account&#39;s custom contact fields. Fields the account does not have are ignored. | [optional] 
**consent** | [**ContactConsent**](ContactConsent.md) |  | [optional] 

## Example

```python
from ElasticEmail.models.contact_to_add import ContactToAdd

# TODO update the JSON string below
json = "{}"
# create an instance of ContactToAdd from a JSON string
contact_to_add_instance = ContactToAdd.from_json(json)
# print the JSON string representation of the object
print(ContactToAdd.to_json())

# convert the object into a dict
contact_to_add_dict = contact_to_add_instance.to_dict()
# create an instance of ContactToAdd from a dict
contact_to_add_from_dict = ContactToAdd.from_dict(contact_to_add_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


