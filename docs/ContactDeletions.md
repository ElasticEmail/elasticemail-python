# ContactDeletions

What happened to each address when contacts were deleted by address.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**contacts** | [**List[ContactDeletion]**](ContactDeletion.md) | One entry for each address given, in the order given. | 

## Example

```python
from ElasticEmail.models.contact_deletions import ContactDeletions

# TODO update the JSON string below
json = "{}"
# create an instance of ContactDeletions from a JSON string
contact_deletions_instance = ContactDeletions.from_json(json)
# print the JSON string representation of the object
print(ContactDeletions.to_json())

# convert the object into a dict
contact_deletions_dict = contact_deletions_instance.to_dict()
# create an instance of ContactDeletions from a dict
contact_deletions_from_dict = ContactDeletions.from_dict(contact_deletions_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


