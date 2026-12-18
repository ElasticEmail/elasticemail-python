# ApiKeyChanges

Changes to an API key. Every field is optional: a field left out, or sent as null, keeps its current value.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | New name, unique among the account&#39;s keys. Left out or null keeps the current one. | [optional] 
**access_levels** | [**List[AccessLevel]**](AccessLevel.md) | Access levels the key holds from now on, replacing the current ones. Left out or null keeps the current ones. Give either AccessLevels or Preset, not both. | [optional] 
**preset** | [**ApiKeyPreset**](ApiKeyPreset.md) |  | [optional] 
**expires_at** | **datetime** | New expiry, in UTC, in the future. Left out or null keeps the current one; use RemoveExpiry to remove it. | [optional] 
**remove_expiry** | **bool** | True to remove the expiry, so the key works until it is deleted. Cannot be combined with ExpiresAt. | [optional] 
**allowed_ip_ranges** | **List[str]** | IP addresses and ranges the key can be used from from now on, replacing the current ones. An empty list lets the key be used from any address; left out or null keeps the current ones. | [optional] 

## Example

```python
from ElasticEmail.models.api_key_changes import ApiKeyChanges

# TODO update the JSON string below
json = "{}"
# create an instance of ApiKeyChanges from a JSON string
api_key_changes_instance = ApiKeyChanges.from_json(json)
# print the JSON string representation of the object
print(ApiKeyChanges.to_json())

# convert the object into a dict
api_key_changes_dict = api_key_changes_instance.to_dict()
# create an instance of ApiKeyChanges from a dict
api_key_changes_from_dict = ApiKeyChanges.from_dict(api_key_changes_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


