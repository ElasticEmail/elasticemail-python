# ListChanges

Changes to a list. A field left out, or sent as null, keeps its current value.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | New name, as for a new list. Left out or null keeps the current one; a blank name is refused. A list cannot be renamed while a segment&#39;s rule names it, nor to a name that differs from its own only in letter case. | [optional] 
**allow_unsubscribe** | **bool** | Whether the unsubscribe page lets a recipient leave only this list. Left out or null keeps the current value. | [optional] 

## Example

```python
from ElasticEmail.models.list_changes import ListChanges

# TODO update the JSON string below
json = "{}"
# create an instance of ListChanges from a JSON string
list_changes_instance = ListChanges.from_json(json)
# print the JSON string representation of the object
print(ListChanges.to_json())

# convert the object into a dict
list_changes_dict = list_changes_instance.to_dict()
# create an instance of ListChanges from a dict
list_changes_from_dict = ListChanges.from_dict(list_changes_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


