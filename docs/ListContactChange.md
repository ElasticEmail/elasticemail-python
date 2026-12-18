# ListContactChange

What a request did to one address's contact on a list.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** | The address, as given. | 
**outcome** | [**ListContactOutcome**](ListContactOutcome.md) |  | 

## Example

```python
from ElasticEmail.models.list_contact_change import ListContactChange

# TODO update the JSON string below
json = "{}"
# create an instance of ListContactChange from a JSON string
list_contact_change_instance = ListContactChange.from_json(json)
# print the JSON string representation of the object
print(ListContactChange.to_json())

# convert the object into a dict
list_contact_change_dict = list_contact_change_instance.to_dict()
# create an instance of ListContactChange from a dict
list_contact_change_from_dict = ListContactChange.from_dict(list_contact_change_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


