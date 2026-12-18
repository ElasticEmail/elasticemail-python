# Api5NextStep


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**actor** | [**Api5Actor**](Api5Actor.md) |  | 
**title** | **str** |  | 
**operation** | [**Api5Operation**](Api5Operation.md) |  | [optional] 
**dns_record** | [**Api5DnsRecord**](Api5DnsRecord.md) |  | [optional] 
**request_body** | [**Api5RequestBody**](Api5RequestBody.md) |  | [optional] 
**clears** | **List[str]** |  | 
**documentation_url** | **str** |  | [optional] 

## Example

```python
from ElasticEmail.models.api5_next_step import Api5NextStep

# TODO update the JSON string below
json = "{}"
# create an instance of Api5NextStep from a JSON string
api5_next_step_instance = Api5NextStep.from_json(json)
# print the JSON string representation of the object
print(Api5NextStep.to_json())

# convert the object into a dict
api5_next_step_dict = api5_next_step_instance.to_dict()
# create an instance of Api5NextStep from a dict
api5_next_step_from_dict = Api5NextStep.from_dict(api5_next_step_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


