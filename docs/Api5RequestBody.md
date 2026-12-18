# Api5RequestBody


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**content_type** | **str** |  | 
**parts** | [**List[Api5RequestPart]**](Api5RequestPart.md) |  | 

## Example

```python
from ElasticEmail.models.api5_request_body import Api5RequestBody

# TODO update the JSON string below
json = "{}"
# create an instance of Api5RequestBody from a JSON string
api5_request_body_instance = Api5RequestBody.from_json(json)
# print the JSON string representation of the object
print(Api5RequestBody.to_json())

# convert the object into a dict
api5_request_body_dict = api5_request_body_instance.to_dict()
# create an instance of Api5RequestBody from a dict
api5_request_body_from_dict = Api5RequestBody.from_dict(api5_request_body_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


