# SubaccountCreated

The new subaccount and the API key created with it.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**subaccount** | [**SubaccountDetails**](SubaccountDetails.md) |  | 
**api_key** | **str** | The API key created for the subaccount. Store it securely. API v5 does not provide an operation to read it again; legacy API operations may still return the same key. | 

## Example

```python
from ElasticEmail.models.subaccount_created import SubaccountCreated

# TODO update the JSON string below
json = "{}"
# create an instance of SubaccountCreated from a JSON string
subaccount_created_instance = SubaccountCreated.from_json(json)
# print the JSON string representation of the object
print(SubaccountCreated.to_json())

# convert the object into a dict
subaccount_created_dict = subaccount_created_instance.to_dict()
# create an instance of SubaccountCreated from a dict
subaccount_created_from_dict = SubaccountCreated.from_dict(subaccount_created_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


