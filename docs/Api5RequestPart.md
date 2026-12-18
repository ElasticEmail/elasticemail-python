# Api5RequestPart


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 
**content_type** | **str** |  | 
**required** | **bool** |  | 
**repeatable** | **bool** |  | 

## Example

```python
from ElasticEmail.models.api5_request_part import Api5RequestPart

# TODO update the JSON string below
json = "{}"
# create an instance of Api5RequestPart from a JSON string
api5_request_part_instance = Api5RequestPart.from_json(json)
# print the JSON string representation of the object
print(Api5RequestPart.to_json())

# convert the object into a dict
api5_request_part_dict = api5_request_part_instance.to_dict()
# create an instance of Api5RequestPart from a dict
api5_request_part_from_dict = Api5RequestPart.from_dict(api5_request_part_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


