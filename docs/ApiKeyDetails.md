# ApiKeyDetails

An API key, without its token, which is returned only when the key is created.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | Name of the key, unique on the account, used in its path. | 
**access_levels** | [**List[AccessLevel]**](AccessLevel.md) | Access levels the key holds. An operation the key calls is refused with forbidden unless the key holds the access level the operation names in x-access-level. | 
**created_at** | **datetime** | When the key was created. | 
**last_used_at** | **datetime** | When the key was last used, when it has been. | [optional] 
**expires_at** | **datetime** | When the key stops working, when it was given an expiry. A key without one works until it is deleted. | [optional] 
**allowed_ip_ranges** | **List[str]** | IP addresses and ranges (single address, CIDR or a-b range) the key can be used from. Empty when it can be used from any address. | 

## Example

```python
from ElasticEmail.models.api_key_details import ApiKeyDetails

# TODO update the JSON string below
json = "{}"
# create an instance of ApiKeyDetails from a JSON string
api_key_details_instance = ApiKeyDetails.from_json(json)
# print the JSON string representation of the object
print(ApiKeyDetails.to_json())

# convert the object into a dict
api_key_details_dict = api_key_details_instance.to_dict()
# create an instance of ApiKeyDetails from a dict
api_key_details_from_dict = ApiKeyDetails.from_dict(api_key_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


