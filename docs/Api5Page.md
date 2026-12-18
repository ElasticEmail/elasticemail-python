# Api5Page


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**limit** | **int** |  | 
**offset** | **int** |  | 
**has_more** | **bool** |  | 
**total** | **int** |  | [optional] 

## Example

```python
from ElasticEmail.models.api5_page import Api5Page

# TODO update the JSON string below
json = "{}"
# create an instance of Api5Page from a JSON string
api5_page_instance = Api5Page.from_json(json)
# print the JSON string representation of the object
print(Api5Page.to_json())

# convert the object into a dict
api5_page_dict = api5_page_instance.to_dict()
# create an instance of Api5Page from a dict
api5_page_from_dict = Api5Page.from_dict(api5_page_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


