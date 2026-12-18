# NewApiKey

An API key just created, with its token. The token is in this response only and can never be read again.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**token** | **str** | The key&#39;s secret, sent in the X-Auth-Token header to authenticate. Returned only in this response and never again: store it now. If it is lost, delete the key and create a new one. | 
**api_key** | [**ApiKeyDetails**](ApiKeyDetails.md) |  | 

## Example

```python
from ElasticEmail.models.new_api_key import NewApiKey

# TODO update the JSON string below
json = "{}"
# create an instance of NewApiKey from a JSON string
new_api_key_instance = NewApiKey.from_json(json)
# print the JSON string representation of the object
print(NewApiKey.to_json())

# convert the object into a dict
new_api_key_dict = new_api_key_instance.to_dict()
# create an instance of NewApiKey from a dict
new_api_key_from_dict = NewApiKey.from_dict(new_api_key_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


