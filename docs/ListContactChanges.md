# ListContactChanges

A list, and what a request did to the contacts it gave by address.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**list** | [**ListDetails**](ListDetails.md) |  | 
**contacts** | [**List[ListContactChange]**](ListContactChange.md) | One entry for each address given, in the order given; empty when none was given. | 

## Example

```python
from ElasticEmail.models.list_contact_changes import ListContactChanges

# TODO update the JSON string below
json = "{}"
# create an instance of ListContactChanges from a JSON string
list_contact_changes_instance = ListContactChanges.from_json(json)
# print the JSON string representation of the object
print(ListContactChanges.to_json())

# convert the object into a dict
list_contact_changes_dict = list_contact_changes_instance.to_dict()
# create an instance of ListContactChanges from a dict
list_contact_changes_from_dict = ListContactChanges.from_dict(list_contact_changes_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


