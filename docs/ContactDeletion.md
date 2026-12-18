# ContactDeletion

What happened to one address when contacts were deleted by address.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** | The email address, as given. | 
**outcome** | [**ContactDeleteOutcome**](ContactDeleteOutcome.md) |  | 

## Example

```python
from ElasticEmail.models.contact_deletion import ContactDeletion

# TODO update the JSON string below
json = "{}"
# create an instance of ContactDeletion from a JSON string
contact_deletion_instance = ContactDeletion.from_json(json)
# print the JSON string representation of the object
print(ContactDeletion.to_json())

# convert the object into a dict
contact_deletion_dict = contact_deletion_instance.to_dict()
# create an instance of ContactDeletion from a dict
contact_deletion_from_dict = ContactDeletion.from_dict(contact_deletion_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


