# ContactsDeleted

How many contacts a delete by rule deleted.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**count** | **int** | The number of contacts deleted. | 

## Example

```python
from ElasticEmail.models.contacts_deleted import ContactsDeleted

# TODO update the JSON string below
json = "{}"
# create an instance of ContactsDeleted from a JSON string
contacts_deleted_instance = ContactsDeleted.from_json(json)
# print the JSON string representation of the object
print(ContactsDeleted.to_json())

# convert the object into a dict
contacts_deleted_dict = contacts_deleted_instance.to_dict()
# create an instance of ContactsDeleted from a dict
contacts_deleted_from_dict = ContactsDeleted.from_dict(contacts_deleted_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


