# Api5Poll


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**operation** | [**Api5Operation**](Api5Operation.md) |  | 
**after_seconds** | **int** |  | 
**max_attempts** | **int** |  | 
**until_state** | [**Api5State**](Api5State.md) |  | [optional] 

## Example

```python
from ElasticEmail.models.api5_poll import Api5Poll

# TODO update the JSON string below
json = "{}"
# create an instance of Api5Poll from a JSON string
api5_poll_instance = Api5Poll.from_json(json)
# print the JSON string representation of the object
print(Api5Poll.to_json())

# convert the object into a dict
api5_poll_dict = api5_poll_instance.to_dict()
# create an instance of Api5Poll from a dict
api5_poll_from_dict = Api5Poll.from_dict(api5_poll_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


