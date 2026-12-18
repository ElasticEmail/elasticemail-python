# ApiKeyToAdd

An API key to create. Give either AccessLevels or Preset, not both.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | Name to create the key under, unique among the account&#39;s keys, at most 100 characters and without /, \\, tab or line feed. | 
**access_levels** | [**List[AccessLevel]**](AccessLevel.md) | Access levels to grant. Each must be on the account&#39;s plan and held by the key making this call. SendSmtp cannot be granted to an API key: create an SMTP credential for that. | [optional] 
**preset** | [**ApiKeyPreset**](ApiKeyPreset.md) |  | [optional] 
**expires_at** | **datetime** | When the key stops working, in UTC; it must be in the future. Left out, the key works until it is deleted. | [optional] 
**allowed_ip_ranges** | **List[str]** | IP addresses and ranges (single address, CIDR or a-b range) the key can be used from. Left out or empty, the key can be used from any address. | [optional] 

## Example

```python
from ElasticEmail.models.api_key_to_add import ApiKeyToAdd

# TODO update the JSON string below
json = "{}"
# create an instance of ApiKeyToAdd from a JSON string
api_key_to_add_instance = ApiKeyToAdd.from_json(json)
# print the JSON string representation of the object
print(ApiKeyToAdd.to_json())

# convert the object into a dict
api_key_to_add_dict = api_key_to_add_instance.to_dict()
# create an instance of ApiKeyToAdd from a dict
api_key_to_add_from_dict = ApiKeyToAdd.from_dict(api_key_to_add_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


