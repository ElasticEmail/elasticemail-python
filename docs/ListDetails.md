# ListDetails

A list.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The list&#39;s name, unique among the account&#39;s lists and segments. | 
**public_list_id** | **UUID** | The list&#39;s public identifier, which sign-up forms and unsubscribe pages use to refer to the list. | [optional] 
**date_added** | **datetime** | When the list was created. | 
**allow_unsubscribe** | **bool** | Whether the unsubscribe page lets a recipient leave only this list, rather than unsubscribe from all email. | 

## Example

```python
from ElasticEmail.models.list_details import ListDetails

# TODO update the JSON string below
json = "{}"
# create an instance of ListDetails from a JSON string
list_details_instance = ListDetails.from_json(json)
# print the JSON string representation of the object
print(ListDetails.to_json())

# convert the object into a dict
list_details_dict = list_details_instance.to_dict()
# create an instance of ListDetails from a dict
list_details_from_dict = ListDetails.from_dict(list_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


