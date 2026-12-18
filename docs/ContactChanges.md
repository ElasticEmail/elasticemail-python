# ContactChanges

Changes to a contact. Only the fields given change.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**first_name** | **str** | The contact&#39;s new first name; an empty value clears it. Leave out to keep it. | [optional] 
**last_name** | **str** | The contact&#39;s new last name; an empty value clears it. Leave out to keep it. | [optional] 
**custom_fields** | [**List[ContactCustomField]**](ContactCustomField.md) | New values for some of the account&#39;s custom contact fields; an empty value clears one. Fields left out keep their values, and fields the account does not have are ignored. | [optional] 

## Example

```python
from ElasticEmail.models.contact_changes import ContactChanges

# TODO update the JSON string below
json = "{}"
# create an instance of ContactChanges from a JSON string
contact_changes_instance = ContactChanges.from_json(json)
# print the JSON string representation of the object
print(ContactChanges.to_json())

# convert the object into a dict
contact_changes_dict = contact_changes_instance.to_dict()
# create an instance of ContactChanges from a dict
contact_changes_from_dict = ContactChanges.from_dict(contact_changes_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


