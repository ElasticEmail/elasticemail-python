# Api5Operation


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**operation_id** | **str** |  | 
**method** | **str** |  | 
**path** | **str** |  | 

## Example

```python
from ElasticEmail.models.api5_operation import Api5Operation

# TODO update the JSON string below
json = "{}"
# create an instance of Api5Operation from a JSON string
api5_operation_instance = Api5Operation.from_json(json)
# print the JSON string representation of the object
print(Api5Operation.to_json())

# convert the object into a dict
api5_operation_dict = api5_operation_instance.to_dict()
# create an instance of Api5Operation from a dict
api5_operation_from_dict = Api5Operation.from_dict(api5_operation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


