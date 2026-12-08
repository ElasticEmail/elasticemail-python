# IdentityDetails

Public identity and lifecycle state of the account.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**public_account_id** | **str** | Public key for limited access to your Account such as contact/add so you can use it safely on public websites. | [optional] 
**is_sub** | **bool** | True, if Account is a Sub-Account. Otherwise, false | [optional] 
**is_user** | **bool** |  | [optional] 
**sub_accounts_count** | **int** | The number of Sub-Accounts this Account has. | [optional] 
**status_number** | **int** | Number of status: 1 - Active | [optional] 
**status_formatted** | **str** | Account status: Active | [optional] 
**date_created** | **datetime** | Creation date. | [optional] 

## Example

```python
from ElasticEmail.models.identity_details import IdentityDetails

# TODO update the JSON string below
json = "{}"
# create an instance of IdentityDetails from a JSON string
identity_details_instance = IdentityDetails.from_json(json)
# print the JSON string representation of the object
print(IdentityDetails.to_json())

# convert the object into a dict
identity_details_dict = identity_details_instance.to_dict()
# create an instance of IdentityDetails from a dict
identity_details_from_dict = IdentityDetails.from_dict(identity_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


