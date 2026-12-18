# ListToAdd

A new list.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | Name for the list, at most 128 characters, without an apostrophe, slash, backslash, newline or tab. It must not be the name of another list or segment on the account, nor &#39;All Contacts&#39;, the built-in segment of every contact. | 
**allow_unsubscribe** | **bool** | Whether the unsubscribe page lets a recipient leave only this list, rather than unsubscribe from all email. Left out, it does not. | [optional] 
**emails** | **List[str]** | Addresses of existing contacts to put on the list, at most 1,000. Left out or empty creates an empty list. | [optional] 

## Example

```python
from ElasticEmail.models.list_to_add import ListToAdd

# TODO update the JSON string below
json = "{}"
# create an instance of ListToAdd from a JSON string
list_to_add_instance = ListToAdd.from_json(json)
# print the JSON string representation of the object
print(ListToAdd.to_json())

# convert the object into a dict
list_to_add_dict = list_to_add_instance.to_dict()
# create an instance of ListToAdd from a dict
list_to_add_from_dict = ListToAdd.from_dict(list_to_add_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


