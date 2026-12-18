# SubaccountToAdd

Details for a new subaccount.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** | The email address for the new subaccount. | 
**password** | **str** | The initial password for the new subaccount. | 
**send_activation** | **bool** | Whether to send an activation email. Defaults to false. | [optional] 
**email_settings** | [**EmailSettingsChanges**](EmailSettingsChanges.md) |  | [optional] 

## Example

```python
from ElasticEmail.models.subaccount_to_add import SubaccountToAdd

# TODO update the JSON string below
json = "{}"
# create an instance of SubaccountToAdd from a JSON string
subaccount_to_add_instance = SubaccountToAdd.from_json(json)
# print the JSON string representation of the object
print(SubaccountToAdd.to_json())

# convert the object into a dict
subaccount_to_add_dict = subaccount_to_add_instance.to_dict()
# create an instance of SubaccountToAdd from a dict
subaccount_to_add_from_dict = SubaccountToAdd.from_dict(subaccount_to_add_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


