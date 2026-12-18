# ContactsToAdd

Contacts to add, and the lists to add them to.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**contacts** | [**List[ContactToAdd]**](ContactToAdd.md) | The contacts, at most 1,000, each with its own email address. | 
**list_names** | **List[str]** | Exact names of existing lists to add every contact to. Leave out to add the contacts to no list. | [optional] 

## Example

```python
from ElasticEmail.models.contacts_to_add import ContactsToAdd

# TODO update the JSON string below
json = "{}"
# create an instance of ContactsToAdd from a JSON string
contacts_to_add_instance = ContactsToAdd.from_json(json)
# print the JSON string representation of the object
print(ContactsToAdd.to_json())

# convert the object into a dict
contacts_to_add_dict = contacts_to_add_instance.to_dict()
# create an instance of ContactsToAdd from a dict
contacts_to_add_from_dict = ContactsToAdd.from_dict(contacts_to_add_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


